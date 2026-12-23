import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Eye, EyeOff, Loader2 } from 'lucide-react'
import api, { setRefreshToken } from '../../lib/api'
import useAuthStore from '../../store/authStore'

export default function RegisterPage() {
  const login = useAuthStore((state) => state.login)
  const [form, setForm] = useState({
    full_name: '', username: '', email: '', password: '', confirm: '',
  })
  const [showPw, setShowPw]   = useState(false)
  const [errors, setErrors]   = useState({})
  const [loading, setLoading] = useState(false)

  function set(field, value) {
    setForm((f) => ({ ...f, [field]: value }))
    setErrors((e) => ({ ...e, [field]: '' }))
  }

  function validate() {
    const e = {}
    if (!form.full_name.trim()) e.full_name = 'Full name is required'
    if (!form.username.trim())  e.username  = 'Username is required'
    else if (!/^[a-z0-9_]{3,32}$/i.test(form.username))
      e.username = 'Letters, numbers and _ only (3-32 chars)'
    if (!form.email) e.email = 'Email is required'
    if (!form.password) e.password = 'Password is required'
    else if (form.password.length < 8) e.password = 'Minimum 8 characters'
    if (form.password !== form.confirm) e.confirm = 'Passwords do not match'
    setErrors(e)
    return !Object.keys(e).length
  }

  async function handleSubmit(ev) {
    ev.preventDefault()
    if (loading || !validate()) return
    setLoading(true)
    try {
      const { data } = await api.post('/auth/register', {
        full_name: form.full_name.trim(),
        username:  form.username,
        email:     form.email,
        password:  form.password,
      })
      setRefreshToken(data.refresh_token)
      login(data.access_token, data.user)
    } catch (err) {
      const msg = err.response?.data?.error ?? 'Registration failed'
      setErrors({ form: msg })
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="card p-8 animate-fade-in">
      <h1 className="text-2xl font-bold text-hi mb-1">Create account</h1>
      <p className="text-sm text-lo mb-6">Join Social today</p>

      {errors.form && (
        <div
          role="alert"
          className="mb-4 px-4 py-3 rounded-btn text-sm"
          style={{
            background: 'rgba(239,68,68,0.1)',
            border: '1px solid rgba(239,68,68,0.3)',
            color: 'var(--danger)',
          }}
        >
          {errors.form}
        </div>
      )}

      <form onSubmit={handleSubmit} noValidate className="space-y-4">
        {[
          { field: 'full_name', label: 'Full Name', type: 'text',  placeholder: 'Your name', auto: 'name', maxLength: 100 },
          { field: 'username',  label: 'Username',  type: 'text',  placeholder: 'yourhandle', auto: 'username', maxLength: 32 },
          { field: 'email',     label: 'Email',     type: 'email', placeholder: 'you@example.com', auto: 'email', maxLength: 255 },
        ].map(({ field, label, type, placeholder, auto, maxLength }) => (
          <div key={field}>
            <label htmlFor={field} className="block text-xs font-medium text-lo mb-1.5">{label}</label>
            <input
              id={field}
              type={type}
              maxLength={maxLength}
              value={form[field]}
              onChange={(e) => set(field, e.target.value)}
              placeholder={placeholder}
              autoComplete={auto}
              className={`input-base ${errors[field] ? 'error' : ''}`}
            />
            {errors[field] && (
              <p className="mt-1 text-xs" style={{ color: 'var(--danger)' }}>{errors[field]}</p>
            )}
          </div>
        ))}

        {/* Password */}
        <div>
          <label htmlFor="password" className="block text-xs font-medium text-lo mb-1.5">Password</label>
          <div className="relative">
            <input
              id="password"
              type={showPw ? 'text' : 'password'}
              value={form.password}
              onChange={(e) => set('password', e.target.value)}
              placeholder="••••••••"
              autoComplete="new-password"
              className={`input-base pr-10 ${errors.password ? 'error' : ''}`}
            />
            <button
              type="button"
              aria-label={showPw ? 'Hide password' : 'Show password'}
              onClick={() => setShowPw((v) => !v)}
              className="absolute right-3 top-1/2 -translate-y-1/2 text-lo"
            >
              {showPw ? <EyeOff size={16} /> : <Eye size={16} />}
            </button>
          </div>
          {errors.password && (
            <p className="mt-1 text-xs" style={{ color: 'var(--danger)' }}>{errors.password}</p>
          )}
        </div>

        {/* Confirm */}
        <div>
          <label htmlFor="confirm" className="block text-xs font-medium text-lo mb-1.5">Confirm Password</label>
          <input
            id="confirm"
            type="password"
            value={form.confirm}
            onChange={(e) => set('confirm', e.target.value)}
            placeholder="••••••••"
            autoComplete="new-password"
            className={`input-base ${errors.confirm ? 'error' : ''}`}
          />
          {errors.confirm && (
            <p className="mt-1 text-xs" style={{ color: 'var(--danger)' }}>{errors.confirm}</p>
          )}
        </div>

        <button type="submit" disabled={loading} className="btn-primary w-full mt-2">
          {loading ? <Loader2 size={16} className="animate-spin" /> : null}
          {loading ? 'Creating account…' : 'Create account'}
        </button>
      </form>

      <p className="mt-6 text-center text-sm text-lo">
        Already have an account?{' '}
        <Link to="/login" className="font-medium" style={{ color: 'var(--accent)' }}>
          Sign in
        </Link>
      </p>
    </div>
  )
}
