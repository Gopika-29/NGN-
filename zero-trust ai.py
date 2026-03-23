<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ZeroTrust AI — Real Login</title>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet">
<style>
:root {
  --bg:#050810; --bg2:#090d1a; --bg3:#0d1224; --panel:#0f1628;
  --border:rgba(99,179,237,0.12); --border2:rgba(99,179,237,0.25);
  --accent:#3b82f6; --accent2:#06b6d4; --green:#10b981;
  --red:#ef4444; --amber:#f59e0b; --purple:#8b5cf6;
  --text:#e2e8f0; --muted:#64748b; --dim:#94a3b8;
  --mono:'JetBrains Mono',monospace; --display:'Syne',sans-serif;
}
*{margin:0;padding:0;box-sizing:border-box}
body{background:var(--bg);color:var(--text);font-family:var(--mono);font-size:13px;min-height:100vh;display:flex;flex-direction:column}
body::before{content:'';position:fixed;inset:0;background-image:linear-gradient(rgba(59,130,246,0.04) 1px,transparent 1px),linear-gradient(90deg,rgba(59,130,246,0.04) 1px,transparent 1px);background-size:40px 40px;pointer-events:none;z-index:0}

/* ── LAYOUT ── */
.app{position:relative;z-index:1;display:grid;grid-template-columns:1fr 420px;min-height:100vh}

/* ── LEFT: SECURITY MONITOR ── */
.monitor{background:var(--bg2);border-right:1px solid var(--border);display:flex;flex-direction:column;padding:24px;gap:16px;overflow-y:auto}
.monitor-title{font-family:var(--display);font-size:13px;font-weight:700;color:var(--muted);letter-spacing:3px;text-transform:uppercase}

/* Agent cards */
.agents{display:flex;flex-direction:column;gap:8px}
.agent{background:var(--panel);border:1px solid var(--border);border-radius:6px;padding:12px;transition:border-color 0.4s,background 0.4s}
.agent.scanning{border-color:rgba(59,130,246,0.5);background:rgba(59,130,246,0.04)}
.agent.pass{border-color:rgba(16,185,129,0.5);background:rgba(16,185,129,0.04)}
.agent.fail{border-color:rgba(239,68,68,0.5);background:rgba(239,68,68,0.04)}
.agent.warn{border-color:rgba(245,158,11,0.5);background:rgba(245,158,11,0.04)}
.agent.idle{border-color:var(--border);background:var(--panel)}

.agent-top{display:flex;align-items:center;gap:10px;margin-bottom:8px}
.agent-led{width:8px;height:8px;border-radius:50%;flex-shrink:0;transition:background 0.4s,box-shadow 0.4s}
.led-idle{background:var(--muted)}
.led-blue{background:var(--accent);box-shadow:0 0 8px rgba(59,130,246,0.6);animation:pulse-led 1s ease-in-out infinite}
.led-green{background:var(--green);box-shadow:0 0 8px rgba(16,185,129,0.6)}
.led-red{background:var(--red);box-shadow:0 0 8px rgba(239,68,68,0.8);animation:flash-led 0.5s ease-in-out infinite}
.led-amber{background:var(--amber);box-shadow:0 0 8px rgba(245,158,11,0.6);animation:pulse-led 1.5s ease-in-out infinite}
@keyframes pulse-led{0%,100%{opacity:1}50%{opacity:0.4}}
@keyframes flash-led{0%,100%{opacity:1}50%{opacity:0.1}}

.agent-name{font-size:11px;font-weight:700;color:var(--text);flex:1}
.agent-badge{font-size:10px;font-weight:700;padding:2px 8px;border-radius:3px;letter-spacing:1px}
.badge-idle{color:var(--muted);background:rgba(100,116,139,0.1);border:1px solid rgba(100,116,139,0.2)}
.badge-scanning{color:var(--accent);background:rgba(59,130,246,0.1);border:1px solid rgba(59,130,246,0.3)}
.badge-pass{color:var(--green);background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.3)}
.badge-fail{color:var(--red);background:rgba(239,68,68,0.1);border:1px solid rgba(239,68,68,0.3)}
.badge-warn{color:var(--amber);background:rgba(245,158,11,0.1);border:1px solid rgba(245,158,11,0.3)}

.agent-detail{font-size:11px;color:var(--dim);line-height:1.6;min-height:32px;transition:color 0.3s}
.agent-detail.good{color:var(--green)}
.agent-detail.bad{color:var(--red)}
.agent-detail.warn{color:var(--amber)}

.progress-bar{height:3px;background:rgba(255,255,255,0.05);border-radius:2px;margin-top:8px;overflow:hidden}
.progress-fill{height:3px;border-radius:2px;width:0%;transition:width 0.8s cubic-bezier(0.4,0,0.2,1),background 0.4s}

/* Risk meter */
.risk-section{background:var(--panel);border:1px solid var(--border);border-radius:6px;padding:14px}
.risk-label{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}
.risk-title{font-size:10px;font-weight:700;color:var(--muted);letter-spacing:2px}
.risk-score{font-size:28px;font-weight:700;font-family:var(--display);color:var(--dim);transition:color 0.5s}
.risk-score.low{color:var(--green)}
.risk-score.med{color:var(--amber)}
.risk-score.high{color:var(--red)}
.risk-track{height:8px;background:rgba(255,255,255,0.05);border-radius:4px;overflow:hidden;margin-bottom:6px}
.risk-fill{height:8px;border-radius:4px;width:0%;transition:width 1s cubic-bezier(0.4,0,0.2,1),background 0.5s}
.risk-zones{display:flex;justify-content:space-between;font-size:9px;color:var(--muted)}

/* Event log */
.log-section{flex:1;display:flex;flex-direction:column;gap:6px}
.log-title{font-size:10px;font-weight:700;color:var(--muted);letter-spacing:2px;text-transform:uppercase}
.log-box{background:var(--panel);border:1px solid var(--border);border-radius:6px;padding:10px;flex:1;overflow-y:auto;max-height:220px;display:flex;flex-direction:column;gap:3px}
.log-box::-webkit-scrollbar{width:3px}
.log-box::-webkit-scrollbar-thumb{background:var(--border2);border-radius:2px}
.log-item{font-size:11px;color:var(--dim);padding:3px 0;border-bottom:1px solid rgba(255,255,255,0.03);display:flex;gap:8px;animation:fadein 0.3s ease}
@keyframes fadein{from{opacity:0;transform:translateY(-3px)}to{opacity:1;transform:none}}
.log-item:last-child{border:none}
.log-ts{color:var(--muted);font-size:10px;white-space:nowrap;flex-shrink:0}
.log-msg{flex:1;line-height:1.4}
.log-msg.green{color:var(--green)}
.log-msg.red{color:var(--red)}
.log-msg.amber{color:var(--amber)}
.log-msg.blue{color:var(--accent)}

/* Context info */
.context-box{background:var(--panel);border:1px solid var(--border);border-radius:6px;padding:12px}
.ctx-title{font-size:10px;font-weight:700;color:var(--muted);letter-spacing:2px;margin-bottom:10px;text-transform:uppercase}
.ctx-row{display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px solid rgba(255,255,255,0.04);font-size:11px}
.ctx-row:last-child{border:none}
.ctx-key{color:var(--muted)}
.ctx-val{color:var(--text);font-weight:500}
.ctx-val.green{color:var(--green)}
.ctx-val.red{color:var(--red)}
.ctx-val.amber{color:var(--amber)}

/* ── RIGHT: LOGIN PANEL ── */
.login-panel{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:32px;position:relative}

.login-logo{font-family:var(--display);font-size:22px;font-weight:800;color:#fff;margin-bottom:4px;text-align:center}
.login-logo span{color:var(--accent2)}
.login-sub{font-size:11px;color:var(--muted);margin-bottom:32px;text-align:center;letter-spacing:1px}

/* Screens */
.screen{width:100%;max-width:360px;display:none;animation:screenin 0.4s ease}
.screen.active{display:block}
@keyframes screenin{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}

.form-card{background:var(--panel);border:1px solid var(--border2);border-radius:10px;padding:28px}
.form-title{font-family:var(--display);font-size:16px;font-weight:700;color:#fff;margin-bottom:4px}
.form-subtitle{font-size:11px;color:var(--muted);margin-bottom:24px;line-height:1.5}

.field{margin-bottom:16px}
.field label{display:block;font-size:11px;color:var(--dim);margin-bottom:6px;letter-spacing:0.5px}
.field input{
  width:100%;background:rgba(255,255,255,0.04);border:1px solid var(--border2);
  border-radius:6px;padding:11px 14px;font-family:var(--mono);font-size:13px;
  color:var(--text);outline:none;transition:border-color 0.2s,background 0.2s
}
.field input:focus{border-color:var(--accent);background:rgba(59,130,246,0.05)}
.field input.error{border-color:var(--red);background:rgba(239,68,68,0.05)}
.field input.success{border-color:var(--green);background:rgba(16,185,129,0.05)}
.field-error{font-size:11px;color:var(--red);margin-top:5px;display:none}

.btn{
  width:100%;padding:12px;border-radius:6px;font-family:var(--mono);
  font-size:13px;font-weight:700;cursor:pointer;border:none;
  transition:all 0.2s;letter-spacing:0.5px;margin-top:4px
}
.btn-primary{background:var(--accent);color:#fff}
.btn-primary:hover{background:#2563eb;transform:translateY(-1px)}
.btn-primary:active{transform:translateY(0)}
.btn-primary:disabled{background:var(--muted);cursor:not-allowed;transform:none}
.btn-danger{background:var(--red);color:#fff;margin-top:8px}
.btn-danger:hover{background:#dc2626}
.btn-outline{background:transparent;color:var(--dim);border:1px solid var(--border2);margin-top:8px}
.btn-outline:hover{background:rgba(255,255,255,0.05);color:var(--text)}

/* OTP input */
.otp-wrap{display:flex;gap:10px;justify-content:center;margin:20px 0}
.otp-digit{
  width:48px;height:56px;text-align:center;font-size:22px;font-weight:700;
  background:rgba(255,255,255,0.04);border:1px solid var(--border2);
  border-radius:8px;color:#fff;font-family:var(--display);outline:none;
  transition:border-color 0.2s,background 0.2s
}
.otp-digit:focus{border-color:var(--accent);background:rgba(59,130,246,0.08)}
.otp-digit.filled{border-color:rgba(59,130,246,0.5)}
.otp-digit.wrong{border-color:var(--red);background:rgba(239,68,68,0.08);animation:shake 0.4s ease}
.otp-digit.correct{border-color:var(--green);background:rgba(16,185,129,0.08)}
@keyframes shake{0%,100%{transform:translateX(0)}25%{transform:translateX(-6px)}75%{transform:translateX(6px)}}

.otp-sent-box{background:rgba(59,130,246,0.08);border:1px solid rgba(59,130,246,0.3);border-radius:6px;padding:12px;margin-bottom:16px;font-size:11px;color:var(--accent2);line-height:1.6;text-align:center}
.otp-code-display{font-size:22px;font-weight:700;font-family:var(--display);color:#fff;letter-spacing:8px;margin:4px 0}
.otp-hint{font-size:10px;color:var(--muted);margin-top:4px}

.attempts-warn{font-size:11px;color:var(--amber);text-align:center;margin-top:8px;display:none}

/* Result screens */
.result-icon{font-size:48px;text-align:center;margin-bottom:16px}
.result-title{font-family:var(--display);font-size:20px;font-weight:800;text-align:center;margin-bottom:8px}
.result-msg{font-size:12px;color:var(--dim);text-align:center;line-height:1.7;margin-bottom:20px}
.result-details{background:rgba(255,255,255,0.03);border-radius:6px;padding:12px;margin-bottom:16px}
.rd-row{display:flex;justify-content:space-between;font-size:11px;padding:4px 0;border-bottom:1px solid rgba(255,255,255,0.04)}
.rd-row:last-child{border:none}
.rd-k{color:var(--muted)}
.rd-v{font-weight:500}
.rd-v.green{color:var(--green)}
.rd-v.red{color:var(--red)}
.rd-v.amber{color:var(--amber)}

/* Lockout screen */
.lockout-timer{font-size:36px;font-weight:700;font-family:var(--display);color:var(--red);text-align:center;margin:12px 0}
.lockout-bar{height:6px;background:rgba(239,68,68,0.2);border-radius:3px;margin:8px 0;overflow:hidden}
.lockout-fill{height:6px;background:var(--red);border-radius:3px;transition:width 1s linear}

/* User selector */
.user-selector{margin-bottom:20px}
.user-selector label{font-size:11px;color:var(--dim);display:block;margin-bottom:8px;letter-spacing:0.5px}
.user-list{display:flex;flex-direction:column;gap:6px}
.user-option{
  display:flex;align-items:center;gap:10px;padding:10px 12px;
  background:rgba(255,255,255,0.03);border:1px solid var(--border);
  border-radius:6px;cursor:pointer;transition:all 0.2s
}
.user-option:hover{background:rgba(59,130,246,0.08);border-color:rgba(59,130,246,0.3)}
.user-option.selected{background:rgba(59,130,246,0.1);border-color:rgba(59,130,246,0.5)}
.user-avatar{width:32px;height:32px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;flex-shrink:0}
.user-info{flex:1}
.user-name{font-size:12px;font-weight:700;color:var(--text)}
.user-role{font-size:10px;color:var(--muted)}
.user-risk{font-size:10px;font-weight:700;padding:2px 6px;border-radius:3px}
.risk-low{color:var(--green);background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.3)}
.risk-med{color:var(--amber);background:rgba(245,158,11,0.1);border:1px solid rgba(245,158,11,0.3)}
.risk-high{color:var(--red);background:rgba(239,68,68,0.1);border:1px solid rgba(239,68,68,0.3)}

/* Header bar */
.header-bar{position:fixed;top:0;left:0;right:0;z-index:100;background:rgba(5,8,16,0.95);border-bottom:1px solid var(--border);backdrop-filter:blur(12px);padding:0 24px;height:50px;display:flex;align-items:center;gap:16px}
.hb-logo{font-family:var(--display);font-size:16px;font-weight:800;color:#fff}
.hb-logo span{color:var(--accent2)}
.hb-dot{width:7px;height:7px;border-radius:50%;background:var(--green);box-shadow:0 0 6px rgba(16,185,129,0.6);animation:pulse-led 2s ease-in-out infinite;margin-right:4px}
.hb-status{font-size:11px;color:var(--green);display:flex;align-items:center;gap:5px;margin-left:auto}
.hb-time{font-size:11px;color:var(--muted)}

.pt{padding-top:50px}

/* Notification toast */
.toast{
  position:fixed;bottom:20px;right:20px;z-index:999;
  background:var(--panel);border:1px solid var(--border2);border-radius:8px;
  padding:14px 18px;min-width:280px;max-width:360px;
  animation:toastin 0.3s ease;display:flex;align-items:flex-start;gap:10px
}
.toast.toast-success{border-color:rgba(16,185,129,0.5);background:rgba(16,185,129,0.08)}
.toast.toast-error{border-color:rgba(239,68,68,0.5);background:rgba(239,68,68,0.08)}
.toast.toast-warn{border-color:rgba(245,158,11,0.5);background:rgba(245,158,11,0.08)}
@keyframes toastin{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.toast-icon{font-size:18px;flex-shrink:0;margin-top:1px}
.toast-title{font-size:13px;font-weight:700;color:var(--text);margin-bottom:3px}
.toast-msg{font-size:11px;color:var(--dim);line-height:1.5}
</style>
</head>
<body>

<!-- HEADER -->
<div class="header-bar">
  <div class="hb-logo">ZERO<span>TRUST</span>·AI</div>
  <div style="font-size:10px;color:var(--muted);border:1px solid var(--border);padding:2px 8px;border-radius:3px">CORP NETWORK GATEWAY</div>
  <div class="hb-status"><div class="hb-dot"></div>AGENTS ACTIVE</div>
  <div class="hb-time" id="hb-clock">--:--:--</div>
</div>

<div class="app pt">

  <!-- ── LEFT: SECURITY MONITOR ── -->
  <div class="monitor">
    <div class="monitor-title">Security Monitor</div>

    <!-- Agents -->
    <div class="agents">

      <div class="agent idle" id="ag-identity">
        <div class="agent-top">
          <div class="agent-led led-idle" id="led-identity"></div>
          <div class="agent-name">Identity Verification Agent</div>
          <div class="agent-badge badge-idle" id="badge-identity">IDLE</div>
        </div>
        <div class="agent-detail" id="detail-identity">Waiting for login attempt...</div>
        <div class="progress-bar"><div class="progress-fill" id="prog-identity" style="background:var(--accent)"></div></div>
      </div>

      <div class="agent idle" id="ag-behavior">
        <div class="agent-top">
          <div class="agent-led led-idle" id="led-behavior"></div>
          <div class="agent-name">Behavioral Analysis Agent</div>
          <div class="agent-badge badge-idle" id="badge-behavior">IDLE</div>
        </div>
        <div class="agent-detail" id="detail-behavior">Waiting for user activity...</div>
        <div class="progress-bar"><div class="progress-fill" id="prog-behavior" style="background:var(--accent)"></div></div>
      </div>

      <div class="agent idle" id="ag-otp">
        <div class="agent-top">
          <div class="agent-led led-idle" id="led-otp"></div>
          <div class="agent-name">OTP Verification Agent</div>
          <div class="agent-badge badge-idle" id="badge-otp">IDLE</div>
        </div>
        <div class="agent-detail" id="detail-otp">OTP not yet dispatched...</div>
        <div class="progress-bar"><div class="progress-fill" id="prog-otp" style="background:var(--accent)"></div></div>
      </div>

      <div class="agent idle" id="ag-threat">
        <div class="agent-top">
          <div class="agent-led led-idle" id="led-threat"></div>
          <div class="agent-name">Threat Intelligence Agent</div>
          <div class="agent-badge badge-idle" id="badge-threat">IDLE</div>
        </div>
        <div class="agent-detail" id="detail-threat">No active scan...</div>
        <div class="progress-bar"><div class="progress-fill" id="prog-threat" style="background:var(--accent)"></div></div>
      </div>

    </div>

    <!-- Risk Meter -->
    <div class="risk-section">
      <div class="risk-label">
        <div class="risk-title">LIVE RISK SCORE</div>
        <div class="risk-score" id="risk-score-display">—</div>
      </div>
      <div class="risk-track"><div class="risk-fill" id="risk-fill"></div></div>
      <div class="risk-zones"><span>LOW</span><span>MEDIUM</span><span>HIGH</span><span>CRITICAL</span></div>
    </div>

    <!-- Context -->
    <div class="context-box">
      <div class="ctx-title">Session Context</div>
      <div class="ctx-row"><span class="ctx-key">User</span><span class="ctx-val" id="ctx-user">—</span></div>
      <div class="ctx-row"><span class="ctx-key">Role</span><span class="ctx-val" id="ctx-role">—</span></div>
      <div class="ctx-row"><span class="ctx-key">Login time</span><span class="ctx-val" id="ctx-time">—</span></div>
      <div class="ctx-row"><span class="ctx-key">OTP attempts</span><span class="ctx-val" id="ctx-attempts">0 / 3</span></div>
      <div class="ctx-row"><span class="ctx-key">Login attempts</span><span class="ctx-val" id="ctx-logins">0 / 5</span></div>
      <div class="ctx-row"><span class="ctx-key">Verdict</span><span class="ctx-val" id="ctx-verdict">Pending</span></div>
    </div>

    <!-- Event Log -->
    <div class="log-section">
      <div class="log-title">Live Event Log</div>
      <div class="log-box" id="event-log"></div>
    </div>

  </div>

  <!-- ── RIGHT: LOGIN PANEL ── -->
  <div class="login-panel">
    <div class="login-logo">ZERO<span>TRUST</span>·AI</div>
    <div class="login-sub">Corporate Network Gateway — All access monitored</div>

    <!-- SCREEN 1: User selection -->
    <div class="screen active" id="screen-user">
      <div class="form-card">
        <div class="form-title">Select Account</div>
        <div class="form-subtitle">Choose your user profile to begin authentication</div>

        <div class="user-selector">
          <div class="user-list">
            <div class="user-option selected" onclick="selectUser('alice')" id="uo-alice">
              <div class="user-avatar" style="background:rgba(59,130,246,0.2);color:var(--accent)">AC</div>
              <div class="user-info">
                <div class="user-name">Alice Chen</div>
                <div class="user-role">Senior Engineer · Daily user</div>
              </div>
              <div class="user-risk risk-low">LOW RISK</div>
            </div>
            <div class="user-option" onclick="selectUser('bob')" id="uo-bob">
              <div class="user-avatar" style="background:rgba(245,158,11,0.2);color:var(--amber)">BK</div>
              <div class="user-info">
                <div class="user-name">Bob Kumar</div>
                <div class="user-role">Finance · First login from this device</div>
              </div>
              <div class="user-risk risk-med">MED RISK</div>
            </div>
            <div class="user-option" onclick="selectUser('dave')" id="uo-dave">
              <div class="user-avatar" style="background:rgba(239,68,68,0.2);color:var(--red)">DM</div>
              <div class="user-info">
                <div class="user-name">Dave Miller</div>
                <div class="user-role">Ex-contractor · Flagged account</div>
              </div>
              <div class="user-risk risk-high">HIGH RISK</div>
            </div>
          </div>
        </div>
        <button class="btn btn-primary" onclick="goToLogin()">Continue</button>
      </div>
    </div>

    <!-- SCREEN 2: Password login -->
    <div class="screen" id="screen-login">
      <div class="form-card">
        <div class="form-title">Sign In</div>
        <div class="form-subtitle" id="login-subtitle">Enter your credentials to continue</div>

        <div class="field">
          <label>Username</label>
          <input type="text" id="inp-username" placeholder="username@corp.com" readonly style="opacity:0.7">
        </div>
        <div class="field">
          <label>Password</label>
          <input type="password" id="inp-password" placeholder="Enter your password" oninput="onPasswordType()" onkeydown="if(event.key==='Enter')submitLogin()">
          <div class="field-error" id="pw-error">Incorrect password. Try again.</div>
        </div>

        <div style="font-size:11px;color:var(--muted);margin-bottom:16px;background:rgba(59,130,246,0.06);border:1px solid rgba(59,130,246,0.2);border-radius:5px;padding:10px;line-height:1.7">
          Hint — correct password: <strong style="color:var(--accent2)">password123</strong><br>
          Try a wrong password to see the system react.
        </div>

        <button class="btn btn-primary" id="login-btn" onclick="submitLogin()">Verify Identity</button>
        <button class="btn btn-outline" onclick="goBack('screen-user')">Back</button>
      </div>
    </div>

    <!-- SCREEN 3: OTP -->
    <div class="screen" id="screen-otp">
      <div class="form-card">
        <div class="form-title">OTP Verification</div>
        <div class="form-subtitle">A 6-digit code has been sent to your registered device</div>

        <div class="otp-sent-box">
          Code sent to: <strong id="otp-dest">+91 ●●●● ●● 42</strong><br>
          <div class="otp-code-display" id="otp-display">——————</div>
          <div class="otp-hint">This code expires in <span id="otp-timer">60</span>s · Check the display above</div>
        </div>

        <div class="otp-wrap">
          <input class="otp-digit" id="od0" maxlength="1" oninput="otpInput(0)" onkeydown="otpKey(event,0)">
          <input class="otp-digit" id="od1" maxlength="1" oninput="otpInput(1)" onkeydown="otpKey(event,1)">
          <input class="otp-digit" id="od2" maxlength="1" oninput="otpInput(2)" onkeydown="otpKey(event,2)">
          <input class="otp-digit" id="od3" maxlength="1" oninput="otpInput(3)" onkeydown="otpKey(event,3)">
          <input class="otp-digit" id="od4" maxlength="1" oninput="otpInput(4)" onkeydown="otpKey(event,4)">
          <input class="otp-digit" id="od5" maxlength="1" oninput="otpInput(5)" onkeydown="otpKey(event,5)">
        </div>

        <div class="attempts-warn" id="otp-warn">
          <span id="otp-warn-msg">Wrong code. 2 attempts remaining.</span>
        </div>

        <button class="btn btn-primary" id="otp-verify-btn" onclick="verifyOTP()" disabled>Verify Code</button>
        <button class="btn btn-outline" onclick="resendOTP()">Resend Code</button>
      </div>
    </div>

    <!-- SCREEN 4: ACCESS GRANTED -->
    <div class="screen" id="screen-success">
      <div class="form-card" style="text-align:center">
        <div class="result-icon">✓</div>
        <div class="result-title" style="color:var(--green)">Access Granted</div>
        <div class="result-msg">All security checks passed. Your session is active and monitored.</div>
        <div class="result-details">
          <div class="rd-row"><span class="rd-k">User</span><span class="rd-v green" id="s-user">—</span></div>
          <div class="rd-row"><span class="rd-k">Identity check</span><span class="rd-v green">PASSED</span></div>
          <div class="rd-row"><span class="rd-k">OTP verification</span><span class="rd-v green">PASSED</span></div>
          <div class="rd-row"><span class="rd-k">Threat check</span><span class="rd-v green">CLEAN</span></div>
          <div class="rd-row"><span class="rd-k">Risk score</span><span class="rd-v green" id="s-risk">—</span></div>
          <div class="rd-row"><span class="rd-k">Session token</span><span class="rd-v green" id="s-token">—</span></div>
        </div>
        <button class="btn btn-primary" onclick="resetAll()">Logout & Try Again</button>
      </div>
    </div>

    <!-- SCREEN 5: ACCESS DENIED (wrong OTP) -->
    <div class="screen" id="screen-denied">
      <div class="form-card" style="text-align:center">
        <div class="result-icon">✗</div>
        <div class="result-title" style="color:var(--red)">Access Denied</div>
        <div class="result-msg" id="denied-msg">OTP verification failed 3 times. Account temporarily suspended.</div>
        <div class="result-details">
          <div class="rd-row"><span class="rd-k">User</span><span class="rd-v red" id="d-user">—</span></div>
          <div class="rd-row"><span class="rd-k">Reason</span><span class="rd-v red" id="d-reason">—</span></div>
          <div class="rd-row"><span class="rd-k">Action taken</span><span class="rd-v red" id="d-action">—</span></div>
          <div class="rd-row"><span class="rd-k">Alert sent</span><span class="rd-v amber">Security team notified</span></div>
          <div class="rd-row"><span class="rd-k">IP flagged</span><span class="rd-v red">Yes — logged</span></div>
        </div>
        <button class="btn btn-primary" onclick="resetAll()">Try Again</button>
      </div>
    </div>

    <!-- SCREEN 6: LOCKOUT -->
    <div class="screen" id="screen-lockout">
      <div class="form-card" style="text-align:center">
        <div class="result-icon">⊘</div>
        <div class="result-title" style="color:var(--red)">Account Locked</div>
        <div class="result-msg">Too many failed login attempts. Account locked for security.</div>
        <div class="lockout-timer" id="lockout-countdown">30</div>
        <div style="font-size:11px;color:var(--muted);margin-bottom:8px">seconds until unlock</div>
        <div class="lockout-bar"><div class="lockout-fill" id="lockout-bar" style="width:100%"></div></div>
        <div style="font-size:11px;color:var(--dim);margin-top:12px;line-height:1.6">Security team has been alerted.<br>This incident has been logged.</div>
      </div>
    </div>

  </div><!-- /login-panel -->

</div><!-- /app -->

<script>
// ── STATE ──
const S = {
  selectedUser: 'alice',
  generatedOTP: '',
  otpAttempts: 0,
  loginAttempts: 0,
  maxOTP: 3,
  maxLogin: 5,
  otpTimerInterval: null,
  otpSeconds: 60,
  lockoutInterval: null,
  riskScore: 0,
  logCount: 0,
};

// ── USER PROFILES ──
const USERS = {
  alice: {
    name: 'Alice Chen', email: 'alice.chen@corp.com', role: 'Senior Engineer',
    password: 'password123', phone: '+91 ●●●● ●● 42',
    baseRisk: 8, behaviorNote: 'Daily login, normal hours, managed device',
    threatNote: 'Account clean, no suspicious history',
  },
  bob: {
    name: 'Bob Kumar', email: 'bob.kumar@corp.com', role: 'Finance Analyst',
    password: 'password123', phone: '+91 ●●●● ●● 17',
    baseRisk: 38, behaviorNote: 'New device detected, uncommon login time',
    threatNote: 'No threat history, but new device increases risk',
  },
  dave: {
    name: 'Dave Miller', email: 'dave.miller@corp.com', role: 'Ex-Contractor',
    password: 'password123', phone: '+91 ●●●● ●● 89',
    baseRisk: 72, behaviorNote: 'Account flagged — contract expired 45 days ago',
    threatNote: 'Multiple policy violations on record',
  },
};

// ── CLOCK ──
setInterval(() => {
  document.getElementById('hb-clock').textContent = new Date().toTimeString().slice(0,8);
}, 1000);

// ── AGENT HELPERS ──
function setAgent(id, state, badge, detail, progress, detailCls) {
  const ag = document.getElementById('ag-'+id);
  const led = document.getElementById('led-'+id);
  const bd = document.getElementById('badge-'+id);
  const dt = document.getElementById('detail-'+id);
  const pr = document.getElementById('prog-'+id);

  ag.className = 'agent ' + (state || 'idle');
  led.className = 'agent-led ' + ({
    idle:'led-idle', scanning:'led-blue', pass:'led-green',
    fail:'led-red', warn:'led-amber'
  }[state] || 'led-idle');
  bd.className = 'agent-badge badge-' + (badge || 'idle');
  bd.textContent = ({
    idle:'IDLE', scanning:'SCANNING', pass:'PASSED',
    fail:'FAILED', warn:'WARNING'
  }[badge] || badge || 'IDLE');
  dt.textContent = detail;
  dt.className = 'agent-detail' + (detailCls ? ' '+detailCls : '');
  pr.style.width = progress + '%';
  pr.style.background = {
    idle:'var(--muted)', scanning:'var(--accent)',
    pass:'var(--green)', fail:'var(--red)', warn:'var(--amber)'
  }[state] || 'var(--accent)';
}

function setRisk(score) {
  S.riskScore = score;
  const el = document.getElementById('risk-score-display');
  const fill = document.getElementById('risk-fill');
  el.textContent = score === null ? '—' : score + '%';
  el.className = 'risk-score ' + (score === null ? '' : score < 35 ? 'low' : score < 65 ? 'med' : 'high');
  fill.style.width = (score || 0) + '%';
  fill.style.background = score < 35 ? 'var(--green)' : score < 65 ? 'var(--amber)' : 'var(--red)';
}

function addLog(msg, cls) {
  const box = document.getElementById('event-log');
  const ts = new Date().toTimeString().slice(0,8);
  const el = document.createElement('div');
  el.className = 'log-item';
  el.innerHTML = `<span class="log-ts">${ts}</span><span class="log-msg ${cls||''}">${msg}</span>`;
  box.insertBefore(el, box.firstChild);
  if (box.children.length > 60) box.removeChild(box.lastChild);
}

function showToast(type, title, msg) {
  const old = document.querySelector('.toast');
  if (old) old.remove();
  const t = document.createElement('div');
  t.className = 'toast toast-' + type;
  const icons = {success:'✓', error:'✗', warn:'!'};
  t.innerHTML = `<div class="toast-icon">${icons[type]||'i'}</div><div><div class="toast-title">${title}</div><div class="toast-msg">${msg}</div></div>`;
  document.body.appendChild(t);
  setTimeout(() => t && t.remove(), 5000);
}

function setCtx(key, val, cls) {
  const el = document.getElementById('ctx-' + key);
  if (!el) return;
  el.textContent = val;
  el.className = 'ctx-val' + (cls ? ' '+cls : '');
}

// ── SCREENS ──
function showScreen(id) {
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  document.getElementById('screen-' + id).classList.add('active');
}

// ── STEP 1: SELECT USER ──
function selectUser(uid) {
  S.selectedUser = uid;
  document.querySelectorAll('.user-option').forEach(el => el.classList.remove('selected'));
  document.getElementById('uo-' + uid).classList.add('selected');
}

function goToLogin() {
  const u = USERS[S.selectedUser];
  document.getElementById('inp-username').value = u.email;
  document.getElementById('inp-password').value = '';
  document.getElementById('pw-error').style.display = 'none';
  document.getElementById('inp-password').className = '';
  document.getElementById('login-subtitle').textContent = 'Hello ' + u.name.split(' ')[0] + ', enter your password';
  setCtx('user', u.name);
  setCtx('role', u.role);
  setCtx('time', new Date().toTimeString().slice(0,8));
  setCtx('attempts', '0 / 3');
  setCtx('logins', '0 / 5');
  setCtx('verdict', 'Pending');

  // Identity agent activates
  setAgent('identity', 'scanning', 'scanning', 'User selected — verifying account status...', 30);
  addLog('Login attempt started — user: ' + u.email, 'blue');

  setTimeout(() => {
    const risk = u.baseRisk;
    const isHighRisk = risk > 50;
    setAgent('identity', isHighRisk ? 'warn' : 'pass',
      isHighRisk ? 'warn' : 'pass',
      isHighRisk ? 'Account flagged — elevated monitoring active' : 'Account verified — status normal',
      100, isHighRisk ? 'warn' : 'good');
    addLog('Identity agent: ' + (isHighRisk ? 'FLAGGED — ' + u.behaviorNote : 'Account status OK'), isHighRisk ? 'amber' : 'green');

    // Behavior agent
    setAgent('behavior', 'scanning', 'scanning', 'Analyzing login pattern vs baseline...', 50);
    setTimeout(() => {
      setAgent('behavior', isHighRisk ? 'warn' : 'pass',
        isHighRisk ? 'warn' : 'pass',
        u.behaviorNote, 100, isHighRisk ? 'warn' : 'good');
      addLog('Behavior agent: ' + u.behaviorNote, isHighRisk ? 'amber' : 'green');
      setRisk(risk);
    }, 800);
  }, 600);

  showScreen('login');
}

function goBack(scr) { showScreen(scr.replace('screen-','')); }

// ── STEP 2: PASSWORD ──
function onPasswordType() {
  document.getElementById('inp-password').classList.remove('error');
  document.getElementById('pw-error').style.display = 'none';
}

function submitLogin() {
  const u = USERS[S.selectedUser];
  const pw = document.getElementById('inp-password').value;
  const btn = document.getElementById('login-btn');

  if (!pw) return;

  btn.disabled = true;
  btn.textContent = 'Verifying...';

  addLog('Password submitted — running credential check...', 'blue');
  setAgent('identity', 'scanning', 'scanning', 'Checking password hash...', 70);

  setTimeout(() => {
    if (pw === u.password) {
      // CORRECT PASSWORD
      S.loginAttempts = 0;
      setAgent('identity', 'pass', 'pass', 'Password correct — MFA required', 100, 'good');
      addLog('Password verified — dispatching OTP', 'green');
      document.getElementById('inp-password').classList.add('success');
      btn.disabled = false;
      btn.textContent = 'Verify Identity';
      setCtx('verdict', 'MFA Required');
      dispatchOTP();
    } else {
      // WRONG PASSWORD
      S.loginAttempts++;
      setCtx('logins', S.loginAttempts + ' / 5');
      const remaining = 5 - S.loginAttempts;

      document.getElementById('inp-password').classList.add('error');
      document.getElementById('pw-error').style.display = 'block';
      document.getElementById('pw-error').textContent = remaining > 0
        ? `Wrong password. ${remaining} attempt${remaining===1?'':'s'} remaining.`
        : 'Too many failed attempts.';

      setAgent('identity', 'fail', 'fail',
        'Password incorrect — attempt ' + S.loginAttempts + ' of 5', 100, 'bad');
      addLog('Wrong password — attempt ' + S.loginAttempts + '/5 from user: ' + u.email, 'red');

      // Update risk
      const newRisk = Math.min(100, u.baseRisk + S.loginAttempts * 15);
      setRisk(newRisk);

      btn.disabled = false;
      btn.textContent = 'Verify Identity';

      if (S.loginAttempts >= 5) {
        triggerLockout('Too many failed password attempts', 'Password brute force attempt', 'Account locked 30s');
      } else {
        showToast('error', 'Wrong Password', `${remaining} attempt${remaining===1?'':'s'} left before lockout`);
      }
    }
  }, 900);
}

// ── STEP 3: OTP ──
function generateOTP() {
  return Math.floor(100000 + Math.random() * 900000).toString();
}

function dispatchOTP() {
  const u = USERS[S.selectedUser];
  S.generatedOTP = generateOTP();
  S.otpAttempts = 0;
  setCtx('attempts', '0 / 3');

  document.getElementById('otp-dest').textContent = u.phone;
  document.getElementById('otp-display').textContent = S.generatedOTP;

  // Clear OTP inputs
  for (let i=0; i<6; i++) {
    const d = document.getElementById('od'+i);
    d.value = '';
    d.className = 'otp-digit';
  }
  document.getElementById('otp-warn').style.display = 'none';
  document.getElementById('otp-verify-btn').disabled = true;

  // OTP Agent activates
  setAgent('otp', 'scanning', 'scanning', 'OTP generated and dispatched to device...', 60);
  addLog('OTP dispatched — code sent to ' + u.phone, 'blue');
  setCtx('verdict', 'OTP Sent');

  // Start countdown
  if (S.otpTimerInterval) clearInterval(S.otpTimerInterval);
  S.otpSeconds = 60;
  updateOtpTimer();
  S.otpTimerInterval = setInterval(() => {
    S.otpSeconds--;
    updateOtpTimer();
    if (S.otpSeconds <= 0) {
      clearInterval(S.otpTimerInterval);
      if (document.getElementById('screen-otp').classList.contains('active')) {
        otpExpired();
      }
    }
  }, 1000);

  setTimeout(() => {
    setAgent('otp', 'warn', 'warn', 'OTP sent — awaiting user input (60s window)', 100);
    addLog('OTP window open — waiting for user input', 'amber');
  }, 600);

  // Threat agent
  setAgent('threat', 'scanning', 'scanning', 'Cross-checking session against threat feeds...', 40);
  setTimeout(() => {
    const u2 = USERS[S.selectedUser];
    const isHigh = u2.baseRisk > 50;
    setAgent('threat', isHigh ? 'warn' : 'pass',
      isHigh ? 'warn' : 'pass',
      u2.threatNote, 100, isHigh ? 'warn' : 'good');
    addLog('Threat intel: ' + u2.threatNote, isHigh ? 'amber' : 'green');
    setRisk(Math.min(100, u2.baseRisk + 5));
  }, 1200);

  showScreen('otp');
  setTimeout(() => document.getElementById('od0').focus(), 300);

  showToast('warn', 'OTP Sent', 'Check the code displayed above — enter it to continue');
}

function updateOtpTimer() {
  const el = document.getElementById('otp-timer');
  if (el) el.textContent = S.otpSeconds;
}

function otpExpired() {
  setAgent('otp', 'fail', 'fail', 'OTP expired — code no longer valid', 100, 'bad');
  addLog('OTP expired — user did not verify in time', 'red');
  showToast('error', 'OTP Expired', 'The code has expired. Click Resend to get a new one.');
  for (let i=0; i<6; i++) document.getElementById('od'+i).disabled = true;
  document.getElementById('otp-verify-btn').disabled = true;
}

function resendOTP() {
  if (S.otpTimerInterval) clearInterval(S.otpTimerInterval);
  for (let i=0; i<6; i++) {
    const d = document.getElementById('od'+i);
    d.value=''; d.className='otp-digit'; d.disabled=false;
  }
  addLog('OTP resent — new code generated', 'blue');
  dispatchOTP();
  document.getElementById('od0').focus();
}

// ── OTP INPUT HANDLING ──
function otpInput(idx) {
  const d = document.getElementById('od'+idx);
  const val = d.value.replace(/\D/g,'');
  d.value = val.slice(-1);

  if (d.value) {
    d.classList.add('filled');
    if (idx < 5) document.getElementById('od'+(idx+1)).focus();
  }

  // Enable button when all 6 filled
  const allFilled = Array.from({length:6}, (_,i) => document.getElementById('od'+i).value).every(v=>v);
  document.getElementById('otp-verify-btn').disabled = !allFilled;
}

function otpKey(e, idx) {
  if (e.key === 'Backspace') {
    const d = document.getElementById('od'+idx);
    if (!d.value && idx > 0) { document.getElementById('od'+(idx-1)).focus(); }
  }
  if (e.key === 'Enter') {
    const allFilled = Array.from({length:6}, (_,i) => document.getElementById('od'+i).value).every(v=>v);
    if (allFilled) verifyOTP();
  }
}

// ── STEP 4: VERIFY OTP ──
function verifyOTP() {
  const entered = Array.from({length:6}, (_,i) => document.getElementById('od'+i).value).join('');

  if (entered.length < 6) return;

  setAgent('otp', 'scanning', 'scanning', 'Validating OTP...', 80);
  addLog('OTP entered: ' + entered.slice(0,3) + '●●● — verifying...', 'blue');
  document.getElementById('otp-verify-btn').disabled = true;

  setTimeout(() => {
    if (entered === S.generatedOTP) {
      // ✅ CORRECT OTP
      otpSuccess();
    } else {
      // ✗ WRONG OTP
      otpFail(entered);
    }
  }, 700);
}

function otpSuccess() {
  if (S.otpTimerInterval) clearInterval(S.otpTimerInterval);
  const u = USERS[S.selectedUser];

  setAgent('otp', 'pass', 'pass', 'OTP matched — authentication complete', 100, 'good');
  addLog('OTP verified successfully — granting access', 'green');

  // Final risk
  const finalRisk = Math.max(5, u.baseRisk - 10);
  setRisk(finalRisk);
  setCtx('verdict', 'GRANTED');
  setCtx('verdict', 'GRANTED', 'green');

  // Mark digits correct
  for (let i=0; i<6; i++) document.getElementById('od'+i).className = 'otp-digit correct';

  showToast('success', 'Access Granted', 'All security checks passed. Welcome, ' + u.name.split(' ')[0] + '!');

  // Populate success screen
  document.getElementById('s-user').textContent = u.name + ' (' + u.role + ')';
  document.getElementById('s-risk').textContent = finalRisk + '% — ' + (finalRisk<35?'LOW':finalRisk<65?'MEDIUM':'HIGH');
  document.getElementById('s-token').textContent = 'sess_' + Math.random().toString(36).slice(2,10).toUpperCase();
  addLog('Session started — user ' + u.email + ' authenticated', 'green');

  setTimeout(() => showScreen('success'), 800);
}

function otpFail(entered) {
  S.otpAttempts++;
  const remaining = S.maxOTP - S.otpAttempts;
  setCtx('attempts', S.otpAttempts + ' / 3');

  // Flash digits red
  for (let i=0; i<6; i++) document.getElementById('od'+i).className = 'otp-digit wrong';
  setTimeout(() => {
    for (let i=0; i<6; i++) {
      document.getElementById('od'+i).className = 'otp-digit';
      document.getElementById('od'+i).value = '';
    }
    if (remaining > 0) document.getElementById('od0').focus();
    document.getElementById('otp-verify-btn').disabled = true;
  }, 600);

  // Update risk
  const u = USERS[S.selectedUser];
  const newRisk = Math.min(100, u.baseRisk + S.otpAttempts * 20);
  setRisk(newRisk);

  if (remaining > 0) {
    setAgent('otp', 'fail', 'fail', 'Wrong OTP — ' + remaining + ' attempt' + (remaining===1?'':'s') + ' left', 100, 'bad');
    addLog('Wrong OTP entered — attempt ' + S.otpAttempts + '/3 remaining: ' + remaining, 'red');
    document.getElementById('otp-warn').style.display = 'block';
    document.getElementById('otp-warn-msg').textContent = 'Wrong code. ' + remaining + ' attempt' + (remaining===1?'':'s') + ' remaining.';
    document.getElementById('otp-verify-btn').disabled = true;
    showToast('error', 'Wrong OTP', remaining + ' attempt' + (remaining===1?'':'s') + ' remaining before account is suspended.');
  } else {
    // LOCKED OUT
    triggerOTPDenied(u);
  }
}

function triggerOTPDenied(u) {
  if (S.otpTimerInterval) clearInterval(S.otpTimerInterval);
  setAgent('otp', 'fail', 'fail', 'Max OTP attempts reached — account suspended', 100, 'bad');
  setAgent('threat', 'fail', 'fail', 'Suspicious MFA failure — incident logged', 100, 'bad');
  setRisk(95);
  setCtx('verdict', 'BLOCKED', 'red');

  addLog('SECURITY ALERT — OTP failed 3 times for ' + u.email, 'red');
  addLog('Account suspended — security team notified', 'red');
  addLog('Incident ticket created — IR-' + Math.floor(1000+Math.random()*9000), 'red');

  document.getElementById('d-user').textContent = u.name + ' · ' + u.email;
  document.getElementById('d-reason').textContent = 'OTP verification failed 3 times';
  document.getElementById('d-action').textContent = 'Account suspended for 30 minutes';

  showToast('error', 'Account Suspended', 'Too many wrong OTP attempts. Security team alerted.');
  setTimeout(() => showScreen('denied'), 600);
}

function triggerLockout(reason, logMsg, action) {
  const u = USERS[S.selectedUser];
  setAgent('identity', 'fail', 'fail', 'Account LOCKED — too many failed attempts', 100, 'bad');
  setRisk(98);
  setCtx('verdict', 'LOCKED', 'red');
  addLog('LOCKOUT — ' + logMsg + ' for ' + u.email, 'red');

  let secs = 30;
  document.getElementById('lockout-countdown').textContent = secs;
  document.getElementById('lockout-bar').style.width = '100%';
  showScreen('lockout');

  if (S.lockoutInterval) clearInterval(S.lockoutInterval);
  S.lockoutInterval = setInterval(() => {
    secs--;
    document.getElementById('lockout-countdown').textContent = secs;
    document.getElementById('lockout-bar').style.width = (secs/30*100) + '%';
    if (secs <= 0) {
      clearInterval(S.lockoutInterval);
      resetAll();
      addLog('Account unlocked after timeout — login re-enabled', 'amber');
    }
  }, 1000);

  showToast('error', 'Account Locked', reason + '. Auto-unlock in 30 seconds.');
}

// ── RESET ──
function resetAll() {
  S.generatedOTP = '';
  S.otpAttempts = 0;
  S.loginAttempts = 0;
  if (S.otpTimerInterval) clearInterval(S.otpTimerInterval);
  if (S.lockoutInterval) clearInterval(S.lockoutInterval);

  // Reset agents
  ['identity','behavior','otp','threat'].forEach(id => {
    setAgent(id, 'idle', 'idle', getDefaultMsg(id), 0);
  });
  setRisk(null);
  setCtx('user', '—');
  setCtx('role', '—');
  setCtx('time', '—');
  setCtx('attempts', '0 / 3');
  setCtx('logins', '0 / 5');
  setCtx('verdict', 'Pending');

  // Re-enable inputs
  for (let i=0; i<6; i++) {
    const d = document.getElementById('od'+i);
    d.disabled = false; d.value = ''; d.className = 'otp-digit';
  }

  addLog('Session reset — ready for new login', 'blue');
  showScreen('user');
}

function getDefaultMsg(id) {
  return {
    identity:'Waiting for login attempt...',
    behavior:'Waiting for user activity...',
    otp:'OTP not yet dispatched...',
    threat:'No active scan...'
  }[id];
}

// ── INIT ──
addLog('ZeroTrust AI gateway initialized', 'blue');
addLog('All security agents online — 4/4 active', 'green');
addLog('Threat intelligence feeds connected', 'green');
addLog('Ready — awaiting authentication request', 'blue');
</script>
</body>
</html>
