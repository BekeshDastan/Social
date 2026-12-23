package middleware

import (
	"context"
	"net/http"
	"net/http/httptest"
	"testing"

	userv1 "github.com/bekesh/social/gen/go/user/v1"
	"github.com/gin-gonic/gin"
	"google.golang.org/grpc"
)

type profileClient struct {
	userv1.UserServiceClient
	profile *userv1.UserProfile
}

func (c profileClient) GetProfile(context.Context, *userv1.GetProfileRequest, ...grpc.CallOption) (*userv1.GetProfileResponse, error) {
	return &userv1.GetProfileResponse{User: c.profile}, nil
}

func TestAdminRequiresVerifiedAllowlistedEmail(t *testing.T) {
	for _, tc := range []struct {
		name     string
		email    string
		verified bool
		want     int
	}{
		{"unverified admin address", "admin@example.com", false, http.StatusForbidden},
		{"verified regular user", "user@example.com", true, http.StatusForbidden},
		{"verified admin", "admin@example.com", true, http.StatusNoContent},
	} {
		t.Run(tc.name, func(t *testing.T) {
			client := profileClient{profile: &userv1.UserProfile{Email: tc.email, IsVerified: tc.verified}}
			router := gin.New()
			router.GET("/admin", func(c *gin.Context) {
				c.Set(ctxUserID, "test-user")
			}, Admin(client, []string{"admin@example.com"}), func(c *gin.Context) {
				if !IsAdmin(c) {
					t.Error("expected admin flag")
				}
				c.Status(http.StatusNoContent)
			})
			w := httptest.NewRecorder()
			router.ServeHTTP(w, httptest.NewRequest(http.MethodGet, "/admin", nil))
			if w.Code != tc.want {
				t.Fatalf("got HTTP %d, want %d", w.Code, tc.want)
			}
		})
	}
}
