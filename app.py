@echo off
title FF BIO UPDATER - Setup
echo ========================================
echo    🐉 FF BIO UPDATER - Setup Wizard
echo ========================================
echo.
echo Creating project structure...
echo.

:: ফোল্ডার তৈরি
mkdir "ff-bio-updater"
cd "ff-bio-updater"
mkdir "public"
mkdir "public\css"
mkdir "public\js"

:: ===== index.html =====
echo Creating index.html...
(
echo ^<!DOCTYPE html^>
echo ^<html lang="bn"^>
echo ^<head^>
echo     ^<meta charset="UTF-8"^>
echo     ^<meta name="viewport" content="width=device-width, initial-scale=1.0"^>
echo     ^<title^>🐉 FF BIO UPDATER - PRO^</title^>
echo     ^<link rel="stylesheet" href="css/style.css"^>
echo ^</head^>
echo ^<body^>
echo     ^<div class="container"^>
echo         ^<div class="header"^>
echo             ^<h1^>🐉 FF BIO UPDATER^</h1^>
echo             ^<div class="badge"^>⚡ PRO v3.0^</div^>
echo         ^</div^>
echo         ^<div class="verify-card" id="verifyCard"^>
echo             ^<div class="icon-row"^>
echo                 ^<span^>🤖^</span^>
echo                 ^<h3^>🔒 Human Verification^</h3^>
echo             ^</div^>
echo             ^<p^>Please verify you're human to access the tool^<br^>Protected by advanced security^</p^>
echo             ^<div class="slider-box"^>
echo                 ^<span^>👉 Drag the slider to the right^</span^>
echo                 ^<button class="slide-btn" id="verifyBtn" onclick="verifyHuman()"^>⟳ Slide to verify^</button^>
echo             ^</div^>
echo             ^<div class="status-row"^>
echo                 ^<span id="verifyStatus" style="color: #ff6b6b;"^>⛔ Not Verified^</span^>
echo             ^</div^>
echo         ^</div^>
echo         ^<div class="cred-bar"^>
echo             ^<a href="#"^>🐉 FF BIO UPDATER^</a^>
echo             ^<a href="#" class="highlight"^>⚡ Credit by DEV YT^</a^>
echo             ^<a href="https://t.me/yourchannel" target="_blank"^>📱 TELEGRAM^</a^>
echo             ^<a href="#" onclick="joinChannel()"^>📢 JOINING CHANNEL^</a^>
echo         ^</div^>
echo         ^<div class="bio-section" id="bioSection" style="display: none;"^>
echo             ^<div class="label-row"^>
echo                 ^<span^>✏️ Bio Editor^</span^>
echo                 ^<span^>^<span id="charCount"^>0^</span^> / 250^</span^>
echo             ^</div^>
echo             ^<textarea id="bioInput" placeholder="Write your new bio..." maxlength="250" oninput="updatePreview()"^>^</textarea^>
echo             ^<div class="preview-box"^>
echo                 ^<div class="preview-label"^>📺 Live Preview^</div^>
echo                 ^<div class="preview-content" id="previewText"^>Your bio will appear here^</div^>
echo             ^</div^>
echo             ^<div class="format-group"^>
echo                 ^<button onclick="wrapText('**', '**')"^>Bold^</button^>
echo                 ^<button onclick="wrapText('*', '*')"^>Italic^</button^>
echo                 ^<button onclick="wrapText('~', '~')"^>Curve^</button^>
echo                 ^<button onclick="wrapText('__', '__')"^>Underline^</button^>
echo                 ^<button onclick="wrapText('~~', '~~')"^>Strike^</button^>
echo                 ^<button onclick="clearBio()"^>🗑️ Clear^</button^>
echo             ^</div^>
echo             ^<div class="color-picker-group"^>
echo                 ^<div class="color-dot" style="background:#ffffff;" onclick="changeColor('#ffffff')"^>^</div^>
echo                 ^<div class="color-dot" style="background:#f5c842;" onclick="changeColor('#f5c842')"^>^</div^>
echo                 ^<div class="color-dot" style="background:#ff6b6b;" onclick="changeColor('#ff6b6b')"^>^</div^>
echo                 ^<div class="color-dot" style="background:#4ecdc4;" onclick="changeColor('#4ecdc4')"^>^</div^>
echo                 ^<div class="color-dot" style="background:#a29bfe;" onclick="changeColor('#a29bfe')"^>^</div^>
echo                 ^<div class="color-dot" style="background:#fd79a8;" onclick="changeColor('#fd79a8')"^>^</div^>
echo                 ^<div class="color-dot" style="background:#fdcb6e;" onclick="changeColor('#fdcb6e')"^>^</div^>
echo             ^</div^>
echo         ^</div^>
echo         ^<div class="auth-section" id="authSection" style="display: none;"^>
echo             ^<div class="auth-title"^>🔐 Auth Method^</div^>
echo             ^<div class="auth-options"^>
echo                 ^<button onclick="selectAuth('jwt')" id="authJwt" class="active"^>JWT Token^</button^>
echo                 ^<button onclick="selectAuth('uid')" id="authUid"^>UID ^& Password^</button^>
echo                 ^<button onclick="selectAuth('access')" id="authAccess"^>Access Token^</button^>
echo                 ^<button onclick="selectAuth('eat')" id="authEat"^>EAT Token^</button^>
echo             ^</div^>
echo             ^<div id="authInputFields" style="margin-top: 15px;"^>
echo                 ^<input type="text" id="authInput1" placeholder="Enter JWT Token..." style="width: 100%%; padding: 10px; border-radius: 20px; background: #0a0f1c; border: 1px solid #293756; color: #f0f4ff; margin-bottom: 8px;"^>
echo                 ^<input type="text" id="authInput2" placeholder="Confirm Token..." style="width: 100%%; padding: 10px; border-radius: 20px; background: #0a0f1c; border: 1px solid #293756; color: #f0f4ff;"^>
echo             ^</div^>
echo             ^<div class="region-group"^>
echo                 ^<button onclick="selectRegion('ind')" id="regionInd" class="active"^>🇮🇳 IND - India^</button^>
echo                 ^<button onclick="selectRegion('bd')" id="regionBd"^>🇧🇩 BD - Bangladesh^</button^>
echo                 ^<button onclick="selectRegion('sg')" id="regionSg"^>🇸🇬 SG - Singapore^</button^>
echo                 ^<button onclick="selectRegion('br')" id="regionBr"^>🇧🇷 BR - Brazil^</button^>
echo                 ^<button onclick="selectRegion('us')" id="regionUs"^>🇺🇸 US - USA^</button^>
echo                 ^<button onclick="selectRegion('eu')" id="regionEu"^>🇪🇺 EU - Europe^</button^>
echo             ^</div^>
echo             ^<button id="updateBioBtn" onclick="updateBio()" style="width: 100%%; margin-top: 18px; padding: 14px; background: linear-gradient(145deg, #f5c842, #d4a020); border: none; border-radius: 40px; font-weight: bold; font-size: 18px; color: #0d1422; cursor: pointer; box-shadow: 0 4px 20px rgba(245, 200, 66, 0.3);"^>
echo                 🚀 UPDATE BIO
echo             ^</button^>
echo             ^<div id="statusMessage" style="margin-top: 12px; text-align: center; color: #b2c3e0; font-size: 14px;"^>^</div^>
echo         ^</div^>
echo         ^<div class="footer-verify"^>
echo             ^<span^>🔒 Verify First^</span^>
echo         ^</div^>
echo     ^</div^>
echo     ^<script src="js/script.js"^>^</script^>
echo ^</body^>
echo ^</html^>
) > "public\index.html"

:: ===== style.css =====
echo Creating style.css...
(
echo * {
echo     margin: 0;
echo     padding: 0;
echo     box-sizing: border-box;
echo     font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
echo }
echo body {
echo     background: linear-gradient(145deg, #0b0e1a 0%%, #1a1f2f 100%%);
echo     min-height: 100vh;
echo     display: flex;
echo     justify-content: center;
echo     align-items: center;
echo     padding: 20px;
echo }
echo .container {
echo     max-width: 720px;
echo     width: 100%%;
echo     background: rgba(22, 28, 46, 0.85);
echo     backdrop-filter: blur(12px);
echo     border-radius: 48px;
echo     padding: 35px 28px;
echo     box-shadow: 0 20px 40px rgba(0,0,0,0.7), 0 0 0 1px rgba(255, 215, 0, 0.2);
echo     border: 1px solid rgba(255, 215, 0, 0.15);
echo }
echo .header {
echo     display: flex;
echo     justify-content: space-between;
echo     align-items: center;
echo     margin-bottom: 22px;
echo }
echo .header h1 {
echo     font-size: 28px;
echo     color: #f5e56b;
echo     text-shadow: 0 0 20px #f5b81b;
echo }
echo .header .badge {
echo     background: linear-gradient(145deg, #2a3349, #1a2238);
echo     padding: 6px 18px;
echo     border-radius: 30px;
echo     color: #f5c842;
echo     font-size: 14px;
echo     border: 1px solid #f5c84244;
echo     font-weight: bold;
echo }
echo .verify-card {
echo     background: #131b2b;
echo     border-radius: 30px;
echo     padding: 22px 20px;
echo     margin-bottom: 30px;
echo     border: 1px solid #2d3a55;
echo     transition: all 0.3s;
echo }
echo .verify-card.verified {
echo     border-color: #4ecdc4;
echo     box-shadow: 0 0 30px rgba(78, 205, 196, 0.2);
echo }
echo .icon-row {
echo     display: flex;
echo     align-items: center;
echo     gap: 12px;
echo     margin-bottom: 12px;
echo }
echo .icon-row span {
echo     font-size: 32px;
echo }
echo .icon-row h3 {
echo     color: #dfe7f5;
echo     font-weight: 500;
echo     font-size: 20px;
echo }
echo .verify-card p {
echo     color: #8895b3;
echo     font-size: 14px;
echo     margin-bottom: 18px;
echo }
echo .slider-box {
echo     display: flex;
echo     align-items: center;
echo     background: #0d1422;
echo     border-radius: 50px;
echo     padding: 4px 6px 4px 18px;
echo     border: 1px solid #3f4d70;
echo }
echo .slider-box span {
echo     color: #afc0df;
echo     font-size: 14px;
echo     margin-right: 12px;
echo }
echo .slide-btn {
echo     background: linear-gradient(145deg, #f5c842, #d4a020);
echo     border: none;
echo     color: #0d1422;
echo     font-weight: bold;
echo     padding: 10px 28px;
echo     border-radius: 40px;
echo     cursor: pointer;
echo     box-shadow: 0 0 20px #f5b81b66;
echo     transition: all 0.3s;
echo     margin-left: auto;
echo     font-size: 15px;
echo }
echo .slide-btn:hover {
echo     transform: scale(1.05);
echo     box-shadow: 0 0 30px #f5b81b99;
echo }
echo .cred-bar {
echo     display: flex;
echo     flex-wrap: wrap;
echo     justify-content: space-between;
echo     background: #101826;
echo     padding: 12px 16px;
echo     border-radius: 40px;
echo     margin-bottom: 30px;
echo     border: 1px solid #2b3855;
echo }
echo .cred-bar a {
echo     color: #d2dff5;
echo     text-decoration: none;
echo     font-size: 14px;
echo     font-weight: 500;
echo     padding: 4px 6px;
echo     transition: 0.2s;
echo }
echo .cred-bar a:hover {
echo     color: #f5d742;
echo }
echo .cred-bar .highlight {
echo     color: #f5c842;
echo }
echo .bio-section {
echo     background: #101826;
echo     border-radius: 28px;
echo     padding: 20px 18px;
echo     border: 1px solid #2b3855;
echo     margin-bottom: 24px;
echo }
echo .label-row {
echo     display: flex;
echo     justify-content: space-between;
echo     color: #b2c3e0;
echo     font-size: 15px;
echo     margin-bottom: 8px;
echo }
echo .bio-section textarea {
echo     width: 100%%;
echo     background: #0a0f1c;
echo     border: 2px solid #293756;
echo     border-radius: 20px;
echo     padding: 14px 16px;
echo     color: #f0f4ff;
echo     font-size: 15px;
echo     resize: vertical;
echo     min-height: 90px;
echo     outline: none;
echo }
echo .bio-section textarea:focus {
echo     border-color: #f5c842;
echo }
echo .preview-box {
echo     background: #0a0f1c;
echo     border-radius: 20px;
echo     padding: 18px 16px;
echo     margin-top: 14px;
echo     border: 1px dashed #3c4b6e;
echo }
echo .preview-label {
echo     color: #7f8fb2;
echo     font-size: 13px;
echo     margin-bottom: 6px;
echo }
echo .preview-content {
echo     color: #eef3ff;
echo     font-size: 18px;
echo     min-height: 36px;
echo     word-break: break-word;
echo     transition: 0.3s;
echo }
echo .format-group {
echo     display: flex;
echo     flex-wrap: wrap;
echo     gap: 6px 12px;
echo     margin: 18px 0 8px;
echo }
echo .format-group button {
echo     background: #1d2842;
echo     border: none;
echo     color: #ccd9f0;
echo     padding: 6px 18px;
echo     border-radius: 30px;
echo     font-size: 15px;
echo     font-weight: 500;
echo     cursor: pointer;
echo     border: 1px solid #33405f;
echo     transition: all 0.2s;
echo }
echo .format-group button:hover {
echo     background: #2e3d60;
echo     color: #fff;
echo     transform: translateY(-2px);
echo }
echo .color-picker-group {
echo     display: flex;
echo     gap: 12px;
echo     flex-wrap: wrap;
echo     margin: 12px 0 6px;
echo }
echo .color-dot {
echo     width: 36px;
echo     height: 36px;
echo     border-radius: 40px;
echo     border: 2px solid #2f3d60;
echo     cursor: pointer;
echo     transition: all 0.2s;
echo }
echo .color-dot:hover {
echo     transform: scale(1.15);
echo     border-color: #f5c842;
echo }
echo .auth-section {
echo     background: #101826;
echo     border-radius: 28px;
echo     padding: 18px 16px;
echo     border: 1px solid #2b3855;
echo     margin: 18px 0;
echo }
echo .auth-title {
echo     color: #b2c3e0;
echo     font-size: 15px;
echo     margin-bottom: 12px;
echo }
echo .auth-options {
echo     display: flex;
echo     flex-wrap: wrap;
echo     gap: 6px 8px;
echo }
echo .auth-options button {
echo     background: #1d2842;
echo     border: 1px solid #33405f;
echo     color: #b7c9e2;
echo     padding: 8px 18px;
echo     border-radius: 40px;
echo     font-size: 13px;
echo     cursor: pointer;
echo     transition: all 0.2s;
echo }
echo .auth-options button:hover {
echo     background: #2e3d60;
echo }
echo .auth-options button.active {
echo     background: #f5c842;
echo     color: #0d1422;
echo     border-color: #f5c842;
echo }
echo .region-group {
echo     display: flex;
echo     flex-wrap: wrap;
echo     gap: 6px 10px;
echo     margin-top: 18px;
echo }
echo .region-group button {
echo     background: #0f182a;
echo     border: 1px solid #2a3857;
echo     color: #b0c2e0;
echo     padding: 6px 18px;
echo     border-radius: 40px;
echo     font-size: 14px;
echo     cursor: pointer;
echo     transition: all 0.2s;
echo }
echo .region-group button:hover {
echo     background: #1f2d4e;
echo     border-color: #f5c842;
echo }
echo .region-group button.active {
echo     background: #f5c842;
echo     color: #0d1422;
echo     border-color: #f5c842;
echo }
echo #updateBioBtn {
echo     width: 100%%;
echo     margin-top: 18px;
echo     padding: 14px;
echo     background: linear-gradient(145deg, #f5c842, #d4a020);
echo     border: none;
echo     border-radius: 40px;
echo     font-weight: bold;
echo     font-size: 18px;
echo     color: #0d1422;
echo     cursor: pointer;
echo     box-shadow: 0 4px 20px rgba(245, 200, 66, 0.3);
echo     transition: all 0.3s;
echo }
echo #updateBioBtn:hover {
echo     transform: translateY(-2px);
echo     box-shadow: 0 8px 30px rgba(245, 200, 66, 0.4);
echo }
echo .footer-verify {
echo     text-align: center;
echo     margin-top: 28px;
echo     color: #6f7e9e;
echo     border-top: 1px solid #202d48;
echo     padding-top: 22px;
echo     font-size: 15px;
echo }
echo .footer-verify span {
echo     background: #1c2844;
echo     padding: 6px 24px;
echo     border-radius: 60px;
echo     border: 1px solid #3d4d72;
echo }
echo .status-success { color: #4ecdc4 !important; }
echo .status-error { color: #ff6b6b !important; }
echo .status-loading { color: #f5c842 !important; }
echo @media (max-width: 500px) {
echo     .container { padding: 20px 12px; }
echo     .header h1 { font-size: 22px; }
echo     .cred-bar { flex-direction: column; align-items: center; gap: 8px; }
echo     .slider-box { flex-wrap: wrap; justify-content: center; }
echo     .slider-box span { margin-bottom: 8px; }
echo     .slide-btn { margin: 0 auto; }
echo }
) > "public\css\style.css"

:: ===== script.js =====
echo Creating script.js...
(
echo let isVerified = false;
echo let selectedAuth = 'jwt';
echo let selectedRegion = 'ind';
echo 
echo function verifyHuman() {
echo     const btn = document.getElementById('verifyBtn');
echo     const status = document.getElementById('verifyStatus');
echo     const card = document.getElementById('verifyCard');
echo     const bioSection = document.getElementById('bioSection');
echo     const authSection = document.getElementById('authSection');
echo     btn.textContent = '⏳ Verifying...';
echo     btn.disabled = true;
echo     setTimeout(() => {
echo         isVerified = true;
echo         btn.textContent = '✅ Verified';
echo         btn.style.background = '#4ecdc4';
echo         status.textContent = '✅ Successfully Verified!';
echo         status.style.color = '#4ecdc4';
echo         card.classList.add('verified');
echo         bioSection.style.display = 'block';
echo         authSection.style.display = 'block';
echo         document.querySelector('.footer-verify span').textContent = '✅ Verified User';
echo         showStatus('✅ Verification successful!', 'success');
echo     }, 1500);
echo }
echo 
echo function updatePreview() {
echo     const input = document.getElementById('bioInput');
echo     const preview = document.getElementById('previewText');
echo     const count = document.getElementById('charCount');
echo     let val = input.value;
echo     count.textContent = val.length;
echo     preview.textContent = val || 'Your bio will appear here';
echo     if (val.length > 230) { count.style.color = '#ff6b6b'; } 
echo     else { count.style.color = '#b2c3e0'; }
echo }
echo 
echo function wrapText(open, close) {
echo     const input = document.getElementById('bioInput');
echo     const start = input.selectionStart;
echo     const end = input.selectionEnd;
echo     const selected = input.value.substring(start, end);
echo     if (selected) {
echo         const newText = input.value.substring(0, start) + open + selected + close + input.value.substring(end);
echo         input.value = newText;
echo         input.focus();
echo         input.setSelectionRange(start + open.length, end + open.length);
echo     } else {
echo         const cursor = input.selectionStart;
echo         const newText = input.value.substring(0, cursor) + open + close + input.value.substring(cursor);
echo         input.value = newText;
echo         input.focus();
echo         input.setSelectionRange(cursor + open.length, cursor + open.length);
echo     }
echo     updatePreview();
echo }
echo 
echo function clearBio() {
echo     document.getElementById('bioInput').value = '';
echo     updatePreview();
echo }
echo 
echo function changeColor(color) {
echo     const preview = document.getElementById('previewText');
echo     preview.style.color = color;
echo     document.querySelectorAll('.color-dot').forEach(dot => {
echo         dot.classList.remove('active');
echo         if (dot.style.backgroundColor === color) { dot.classList.add('active'); }
echo     });
echo }
echo 
echo function selectAuth(type) {
echo     selectedAuth = type;
echo     document.querySelectorAll('.auth-options button').forEach(btn => btn.classList.remove('active'));
echo     document.getElementById('auth' + type.charAt(0).toUpperCase() + type.slice(1)).classList.add('active');
echo     const input1 = document.getElementById('authInput1');
echo     const input2 = document.getElementById('authInput2');
echo     const labels = {
echo         'jwt': ['Enter JWT Token', 'Confirm Token'],
echo         'uid': ['Enter UID', 'Enter Password'],
echo         'access': ['Enter Access Token', 'Confirm Token'],
echo         'eat': ['Enter EAT Token', 'Confirm Token']
echo     };
echo     input1.placeholder = labels[type][0];
echo     input2.placeholder = labels[type][1];
echo     if (type === 'uid') { input2.type = 'password'; } 
echo     else { input2.type = 'text'; }
echo }
echo 
echo function selectRegion(region) {
echo     selectedRegion = region;
echo     document.querySelectorAll('.region-group button').forEach(btn => btn.classList.remove('active'));
echo     document.getElementById('region' + region.charAt(0).toUpperCase() + region.slice(1)).classList.add('active');
echo }
echo 
echo function updateBio() {
echo     if (!isVerified) { showStatus('⚠️ Please verify yourself first!', 'error'); return; }
echo     const bio = document.getElementById('bioInput').value.trim();
echo     if (!bio) { showStatus('⚠️ Please write a bio first!', 'error'); return; }
echo     const auth1 = document.getElementById('authInput1').value.trim();
echo     const auth2 = document.getElementById('authInput2').value.trim();
echo     if (!auth1 || !auth2) { showStatus('⚠️ Please fill in all authentication fields!', 'error'); return; }
echo     const btn = document.getElementById('updateBioBtn');
echo     btn.disabled = true;
echo     btn.textContent = '⏳ Updating...';
echo     showStatus('⏳ Updating bio... Please wait.', 'loading');
echo     setTimeout(() => {
echo         showStatus('✅ Bio updated successfully!', 'success');
echo         btn.textContent = '✅ Updated!';
echo         btn.style.background = '#4ecdc4';
echo         console.log('=== FF BIO UPDATE ===');
echo         console.log('Auth Method:', selectedAuth);
echo         console.log('Region:', selectedRegion);
echo         console.log('Bio:', bio);
echo         setTimeout(() => {
echo             btn.disabled = false;
echo             btn.textContent = '🚀 UPDATE BIO';
echo             btn.style.background = 'linear-gradient(145deg, #f5c842, #d4a020)';
echo         }, 2000);
echo     }, 2000);
echo }
echo 
echo function showStatus(message, type) {
echo     const status = document.getElementById('statusMessage');
echo     status.textContent = message;
echo     status.className = '';
echo     if (type === 'success') status.classList.add('status-success');
echo     if (type === 'error') status.classList.add('status-error');
echo     if (type === 'loading') status.classList.add('status-loading');
echo }
echo 
echo function joinChannel() {
echo     alert('📢 Join our Telegram Channel for updates!\n\nLink: https://t.me/yourchannel');
echo }
echo 
echo document.addEventListener('DOMContentLoaded', function() {
echo     selectAuth('jwt');
echo     selectRegion('ind');
echo     updatePreview();
echo     document.getElementById('authInput1').addEventListener('keypress', function(e) {
echo         if (e.key === 'Enter') document.getElementById('authInput2').focus();
echo     });
echo     document.getElementById('authInput2').addEventListener('keypress', function(e) {
echo         if (e.key === 'Enter') updateBio();
echo     });
echo });
) > "public\js\script.js"

:: ===== server.js =====
echo Creating server.js...
(
echo const express = require('express');
echo const cors = require('cors');
echo const path = require('path');
echo const app = express();
echo const PORT = process.env.PORT || 3000;
echo 
echo app.use(cors());
echo app.use(express.json());
echo app.use(express.static('public'));
echo 
echo app.post('/api/update-bio', async (req, res) => {
echo     try {
echo         const { authMethod, credentials, region, bio } = req.body;
echo         if (!authMethod || !credentials || !region || !bio) {
echo             return res.status(400).json({ success: false, message: 'Missing required fields' });
echo         }
echo         if (bio.length > 250) {
echo             return res.status(400).json({ success: false, message: 'Bio exceeds 250 characters' });
echo         }
echo         // ডেমো: যেকোনো নন-খালি ক্রেডেনশিয়াল গ্রহণ করুন
echo         const isValid = credentials.auth1?.length > 0 && credentials.auth2?.length > 0;
echo         if (!isValid) {
echo             return res.status(401).json({ success: false, message: 'Invalid credentials' });
echo         }
echo         res.json({
echo             success: true,
echo             message: 'Bio updated successfully',
echo             data: { region, bio, updatedAt: new Date().toISOString() }
echo         });
echo     } catch (error) {
echo         res.status(500).json({ success: false, message: 'Internal server error' });
echo     }
echo });
echo 
echo app.get('/api/health', (req, res) => {
echo     res.json({ status: 'healthy', timestamp: new Date().toISOString() });
echo });
echo 
echo app.listen(PORT, () => {
echo     console.log(`🚀 Server running on http://localhost:${PORT}`);
echo });
) > "server.js"

:: ===== package.json =====
echo Creating package.json...
(
echo {
echo   "name": "ff-bio-updater",
echo   "version": "3.0.0",
echo   "description": "Free Fire Bio Updater Tool",
echo   "main": "server.js",
echo   "scripts": {
echo     "start": "node server.js"
echo   },
echo   "dependencies": {
echo     "express": "^4.18.2",
echo     "cors": "^2.8.5"
echo   }
echo }
) > "package.json"

:: ===== README.md =====
echo Creating README.md...
(
echo # 🐉 FF BIO UPDATER
echo 
echo ## 📁 Project Structure
echo ```
echo ff-bio-updater/
echo ├── public/
echo │   ├── index.html
echo │   ├── css/
echo │   │   └── style.css
echo │   └── js/
echo │       └── script.js
echo ├── server.js
echo ├── package.json
echo └── README.md
echo ```
echo 
echo ## 🚀 How to Run
echo 1. Install Node.js from https://nodejs.org/
echo 2. Open terminal in project folder
echo 3. Run: `npm install`
echo 4. Run: `npm start`
echo 5. Open browser: http://localhost:3000
echo 
echo ## ⚠️ Disclaimer
echo This is a DEMO tool. Use at your own risk.
echo Never share your real credentials with third-party tools.
) > "README.md"

:: ===== সমাপ্তি =====
echo.
echo ========================================
echo    ✅ All files created successfully!
echo    📁 Location: ff-bio-updater
echo ========================================
echo.
echo 🚀 To run the tool:
echo    1. Install Node.js
echo    2. Open terminal in "ff-bio-updater" folder
echo    3. Run: npm install
echo    4. Run: npm start
echo    5. Open browser: http://localhost:3000
echo.
echo Press any key to exit...
pause > nul