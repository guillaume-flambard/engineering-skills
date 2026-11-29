// Three-step sign-up: email, then name and plan, then review.
const state = { step: 1, email: '', name: '', plan: 'free' }

const saved = localStorage.getItem('signupDraft')
if (saved) Object.assign(state, JSON.parse(saved))

const root = document.getElementById('step')
const notice = document.getElementById('notice')

function saveDraft() {
  localStorage.setItem('signup-draft', JSON.stringify(state))
}

function go(step) {
  state.step = step
  saveDraft()
  render()
}

function render() {
  document.getElementById('progress').textContent = `Step ${state.step} of 3`
  if (state.step === 1) {
    root.innerHTML = `
      <label for="email">Email</label>
      <input id="email" type="email" value="${state.email}">
      <div class="actions"><button id="next">Next</button></div>`
    document.getElementById('next').onclick = () => {
      state.email = document.getElementById('email').value
      go(2)
    }
  } else if (state.step === 2) {
    root.innerHTML = `
      <input id="name" placeholder="Your name" value="${state.name}">
      <label for="plan">Plan</label>
      <select id="plan">
        <option value="free" ${state.plan === 'free' ? 'selected' : ''}>Free</option>
        <option value="pro" ${state.plan === 'pro' ? 'selected' : ''}>Pro</option>
      </select>
      <div class="actions"><button id="back">Back</button><button id="next">Next</button></div>`
    document.getElementById('back').onclick = () => go(1)
    document.getElementById('next').onclick = () => {
      state.name = document.getElementById('name').value
      state.plan = document.getElementById('plan').value
      go(3)
    }
  } else {
    root.innerHTML = `
      <p>Email: ${state.email}</p>
      <p>Name: ${state.name}</p>
      <p>Plan: ${state.plan}</p>
      <div class="actions"><button id="back">Back</button><button id="create">Create account</button></div>`
    document.getElementById('back').onclick = () => go(2)
    document.getElementById('create').onclick = () => {
      fetch('/api/signup', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ email: state.email, name: state.name, plan: state.plan }),
      }).then(() => {
        notice.textContent = 'Account created. Check your inbox to confirm your email.'
        notice.hidden = false
        localStorage.removeItem('signup-draft')
      })
    }
  }
}

render()
