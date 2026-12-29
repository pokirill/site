#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the kubysh.com organic-acquisition cluster.

The pages are intentionally grouped by search intent, not one page per keyword.
Personal finance is YMYL: every page shows methodology/sources and avoids
personalized investment or credit advice.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANDING = ROOT / "landing"
# Спецстраница App Store «Лендинг» (ppid): переходы с сайта видны отдельно в App Store Connect
APP_STORE = "https://apps.apple.com/ru/app/id6778792103?ppid=ad248954-9df5-4e1e-9f9e-236a70021ad9"
MAIN_MODIFIED_DATE = "2026-12-29"
PUBLISHED_DATE = "2026-09-15"
MODIFIED_DATE = "2026-09-18"
HUB_MODIFIED_DATE = "2026-12-29"
SITE_NAME = "Кубыш"
SITE_URL = "https://kubysh.com/"
SOCIAL_IMAGE = "https://kubysh.com/og-cover.jpg"
ABOUT_IMAGE = "https://kubysh.com/img/kirill-popov.jpg"
SEO_ASSET_VERSION = "20261227"
SEO_JS_VERSION = "20261015a"

CSS = r"""*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}body{margin:0;background:#000;color:#fff;font:17px/1.64 Inter,system-ui,-apple-system,sans-serif;-webkit-font-smoothing:antialiased}a{color:#cef16c}header{position:sticky;top:0;z-index:10;background:rgba(0,0,0,.88);backdrop-filter:blur(14px);border-bottom:1px solid rgba(255,255,255,.12)}.wrap{width:min(760px,calc(100% - 36px));margin:auto}.top{height:60px;display:flex;align-items:center;justify-content:space-between;gap:16px}.logo{font:700 20px/1 system-ui;text-decoration:none;color:#fff;letter-spacing:-.04em}.logo span{color:#cef16c}.topnav{display:flex;gap:14px;align-items:center}.topnav a{font-size:14px;text-decoration:none}.install{border:1px solid rgba(206,241,108,.4);border-radius:999px;padding:7px 13px}.crumbs{padding-top:30px;color:rgba(255,255,255,.48);font-size:13px}.crumbs a{color:rgba(255,255,255,.6)}main{padding-bottom:28px}h1,h2,h3{font-family:system-ui,-apple-system,sans-serif;letter-spacing:-.035em;line-height:1.12}h1{font-size:clamp(32px,7vw,48px);margin:18px 0 18px}h2{font-size:clamp(23px,4vw,30px);margin:44px 0 14px}h3{font-size:19px;margin:26px 0 8px}p{color:rgba(255,255,255,.8);margin:0 0 15px}.lead{font-size:20px;color:#fff;border-left:2px solid #cef16c;padding-left:17px;margin-bottom:28px}.answer{background:rgba(206,241,108,.08);border:1px solid rgba(206,241,108,.26);border-radius:16px;padding:18px 20px;margin:24px 0}.answer strong{color:#cef16c}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.card{display:block;background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.12);border-radius:15px;padding:17px;text-decoration:none;color:#fff}.card strong{display:block;margin-bottom:4px}.card span{display:block;color:rgba(255,255,255,.57);font-size:14px}.card:hover{border-color:rgba(206,241,108,.45)}ul,ol{padding-left:22px;color:rgba(255,255,255,.8)}li{margin:7px 0}.steps{counter-reset:s}.steps li{padding-left:5px}.note{font-size:14px;color:rgba(255,255,255,.54);border-left:1px solid rgba(255,255,255,.2);padding-left:13px}.tool{background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.13);border-radius:18px;padding:20px;margin:24px 0}.tool label{display:block;font-size:14px;color:rgba(255,255,255,.65);margin:10px 0 5px}.tool input{width:100%;font:inherit;color:#fff;background:#151515;border:1px solid rgba(255,255,255,.15);border-radius:12px;padding:12px 13px}.tool output{display:block;margin-top:16px;font-size:22px;font-weight:700;color:#cef16c}.faq details{border-bottom:1px solid rgba(255,255,255,.12);padding:15px 0}.faq summary{cursor:pointer;font-weight:650;list-style:none}.faq summary::-webkit-details-marker{display:none}.faq p{margin-top:10px}.cta{margin:46px 0 20px;padding:24px;background:rgba(255,255,255,.045);border:1px solid rgba(206,241,108,.25);border-radius:18px;text-align:center}.cta h2{margin:0 0 10px}.btn{display:inline-block;margin-top:8px;background:#cef16c;color:#090909;text-decoration:none;border-radius:999px;padding:13px 24px;font-weight:700}.related{margin-top:38px}.sources{font-size:14px;color:rgba(255,255,255,.55)}.sources li{margin:5px 0}.updated{font-size:13px;color:rgba(255,255,255,.42);margin-top:26px}footer{border-top:1px solid rgba(255,255,255,.12);margin-top:50px;padding:26px 0 38px;color:rgba(255,255,255,.5);font-size:13px}footer .links{display:flex;flex-wrap:wrap;gap:8px 17px;margin-bottom:10px}footer a{color:rgba(255,255,255,.68)}.cookie-bar{position:fixed;left:16px;right:16px;bottom:16px;z-index:1000;display:flex;align-items:center;gap:18px;max-width:920px;margin:auto;padding:14px 16px;background:rgba(18,18,18,.96);border:1px solid rgba(255,255,255,.2);border-radius:16px;box-shadow:0 18px 56px rgba(0,0,0,.46);font-size:13px;line-height:1.35;opacity:0;transform:translateY(20px);transition:opacity .2s ease,transform .2s ease}.cookie-bar--in{opacity:1;transform:translateY(0)}.cookie-bar__text{margin:0;flex:1 1 auto;color:rgba(255,255,255,.82)}.cookie-bar__text a{color:#cef16c;text-underline-offset:3px}.cookie-bar__btns{display:flex;gap:8px;flex:0 0 auto}.cookie-bar button{font:inherit;border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:9px 13px;cursor:pointer}.cookie-bar__no{background:transparent;color:#fff}.cookie-bar__yes{background:#cef16c;color:#0d0d0d;border-color:#cef16c!important}.byline{margin:-6px 0 22px;font-size:14px;color:rgba(255,255,255,.55)}.byline a{color:rgba(255,255,255,.8)}.app{display:grid;grid-template-columns:190px minmax(0,1fr);gap:24px;align-items:center;margin:28px 0;padding:22px;border:1px solid rgba(206,241,108,.25);border-radius:20px;background:rgba(255,255,255,.04)}.app img{display:block;width:100%;height:auto}.app h2{margin:0 0 10px}.app ul{margin:0 0 14px}.app .btn{margin-top:0}.app .note{margin:12px 0 0;border:0;padding:0}@media(max-width:620px){.app{grid-template-columns:84px minmax(0,1fr);gap:14px;padding:16px}.app .btn{padding:13px 16px;white-space:nowrap}}.download{margin:28px 0;padding:22px;border-radius:20px;background:#cef16c;color:#0a0a0a}.download h2{margin:0 0 8px;color:#0a0a0a}.download p{color:rgba(0,0,0,.72)}.download .btn{background:#0a0a0a;color:#fff;margin:6px 8px 0 0}.download .note{color:rgba(0,0,0,.6);border-color:rgba(0,0,0,.2);margin-top:12px}.data{width:100%;border-collapse:collapse;margin:16px 0 22px;font-size:15px}.data th,.data td{text-align:left;padding:9px 10px;border-bottom:1px solid rgba(255,255,255,.12)}.data td:last-child,.data th:last-child{text-align:right;white-space:nowrap}.data tr.total td{font-weight:700;color:#cef16c}@media(max-width:620px){.data{font-size:14px}.data th,.data td{padding:9px 5px}.data th:first-child,.data td:first-child{padding-left:0}.data th:last-child,.data td:last-child{padding-right:0}.data.wide{font-size:13px}.data.wide th,.data.wide td{padding-left:4px;padding-right:4px}.data.wide th:first-child,.data.wide td:first-child{padding-left:0}.data.wide th:last-child,.data.wide td:last-child{padding-right:0}}.data-wrap{overflow-x:auto}.data.text td:last-child,.data.text th:last-child{text-align:left;white-space:normal}@media(max-width:620px){.wrap{width:min(100% - 30px,760px)}.grid{grid-template-columns:1fr}.topnav .hub{display:none}h1{font-size:34px}.lead{font-size:18px}.card{padding:15px}.cookie-bar{flex-direction:column;align-items:stretch;gap:10px}.cookie-bar__btns{width:100%}.cookie-bar button{flex:1 1 50%}}@media(prefers-reduced-motion:reduce){.cookie-bar{transition:none}}""".strip()

MATERIALS_CSS = r"""
.materials-intro{margin:34px 0 56px;padding:30px;border:1px solid rgba(206,241,108,.24);border-radius:24px;background:radial-gradient(circle at 90% 10%,rgba(113,55,220,.2),transparent 42%),rgba(255,255,255,.035)}.materials-intro-label{margin:0 0 10px;color:#cef16c;font-size:12px;font-weight:750;letter-spacing:.12em;text-transform:uppercase}.materials-intro p:last-child{max-width:650px;margin:0;color:rgba(255,255,255,.72);font-size:18px}.materials-about{margin:54px 0 12px}.materials-about h2{margin-bottom:18px}.materials-about-intro{max-width:650px;color:rgba(255,255,255,.62)}.materials-about-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:12px;margin-top:22px}.materials-about-card{position:relative;overflow:hidden;display:flex;flex-direction:column;min-height:270px;padding:24px;border:1px solid rgba(255,255,255,.14);border-radius:22px;background:linear-gradient(145deg,rgba(113,55,220,.15),rgba(255,255,255,.025));color:#fff;text-decoration:none;transition:transform .2s,border-color .2s}.materials-about-card:hover{transform:translateY(-2px);border-color:rgba(206,241,108,.48)}.materials-about-card:focus-visible{outline:2px solid #cef16c;outline-offset:4px}.materials-about-card small{position:relative;z-index:2;color:#cef16c;font-size:12px;font-weight:750;letter-spacing:.1em;text-transform:uppercase}.materials-about-card strong{position:relative;z-index:2;display:block;max-width:430px;margin:42px 0 12px;font-size:clamp(24px,3.8vw,34px);line-height:1.03;letter-spacing:-.04em}.materials-about-card span{position:relative;z-index:2;display:block;max-width:380px;color:rgba(255,255,255,.62);font-size:15px;line-height:1.5}.materials-about-card b{position:relative;z-index:2;margin-top:auto;color:#cef16c;font-size:22px;font-weight:400}.materials-about-card--story{background:linear-gradient(100deg,#130f19 0%,#0c0c0d 64%)}.materials-about-card--story strong,.materials-about-card--story span{max-width:57%}.materials-about-photo{position:absolute;right:-4%;bottom:-18%;width:49%;height:115%;object-fit:cover;object-position:center top;opacity:.68;filter:saturate(.82)}.materials-about-card--story:after{content:"";position:absolute;z-index:1;inset:0;background:linear-gradient(90deg,#130f19 34%,rgba(19,15,25,.88) 53%,transparent 82%);pointer-events:none}.materials-about-card--method{background:radial-gradient(circle at 90% 10%,rgba(206,241,108,.11),transparent 38%),linear-gradient(145deg,#111509,#090909 64%)}@media(max-width:620px){.materials-intro{margin:26px 0 44px;padding:22px}.materials-intro p:last-child{font-size:16px}.materials-about{margin-top:44px}.materials-about-grid{grid-template-columns:1fr}.materials-about-card{min-height:260px}.materials-about-card--story{min-height:300px}.materials-about-card--story strong,.materials-about-card--story span{max-width:68%}.materials-about-photo{right:-10%;bottom:-8%;width:55%;height:90%}}
""".strip()

MATERIALS_BLOCK = '''
<section class="materials-about" aria-labelledby="materials-about-title">
  <h2 id="materials-about-title">О Кубыше</h2>
  <p class="materials-about-intro">История продукта и принципы, по которым мы объясняем финансовые расчёты</p>
  <div class="materials-about-grid">
    <a class="materials-about-card materials-about-card--story" href="/o-proekte/">
      <small>История проекта</small>
      <strong>Кирилл, Фича и путь к Кубышу</strong>
      <span>От личного вопроса о деньгах до приложения в App Store</span>
      <b aria-hidden="true">→</b>
      <img class="materials-about-photo" src="/img/kirill-popov.jpg" width="746" height="810" alt="" loading="lazy" decoding="async">
    </a>
    <a class="materials-about-card materials-about-card--method" href="/metodologiya/">
      <small>Как мы считаем</small>
      <strong>Формулы, источники и границы</strong>
      <span>Почему расчётам можно доверять и где заканчивается образовательный материал</span>
      <b aria-hidden="true">→</b>
    </a>
  </div>
</section>
'''.strip()

ABOUT_CSS = r"""
.about-wrap{width:min(1040px,calc(100% - 36px));margin:auto}.about-main{padding-bottom:36px}.about-hero{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(280px,.8fr);gap:clamp(34px,5vw,60px);align-items:center;padding:64px 0 40px}.about-kicker{display:inline-flex;align-items:center;gap:9px;margin:0 0 28px;color:#cef16c;font-size:13px;font-weight:700;letter-spacing:.09em;text-transform:uppercase}.about-kicker:before{content:"";width:8px;height:8px;border-radius:50%;background:#cef16c;box-shadow:0 0 22px rgba(206,241,108,.65)}.about-name{display:flex;align-items:center;gap:14px;margin:0 0 15px;color:rgba(255,255,255,.58);font-size:clamp(18px,2vw,23px);font-weight:650;letter-spacing:-.02em}.about-name:after{content:"";width:44px;height:1px;background:rgba(255,255,255,.24)}.about-hero h1{font-size:clamp(46px,6.1vw,72px);line-height:.98;margin:0 0 28px;max-width:720px;letter-spacing:-.045em}.about-hero h1 span{display:block;color:#cef16c}.about-lead{max-width:660px;color:#fff;font-size:clamp(20px,2.4vw,27px);line-height:1.35;margin:0 0 24px}.about-role{display:inline-flex;flex-wrap:wrap;gap:8px 12px;align-items:center;color:rgba(255,255,255,.6);font-size:14px}.about-role strong{color:#fff}.about-photo-wrap{position:relative}.about-photo-wrap:before{content:"";position:absolute;inset:-10% -12%;background:radial-gradient(circle,rgba(113,55,220,.36),transparent 67%);filter:blur(18px)}.about-photo{position:relative;display:block;width:100%;height:auto;border-radius:32px;border:1px solid rgba(255,255,255,.18);box-shadow:0 30px 90px rgba(0,0,0,.48)}.about-caption{position:relative;margin:11px 4px 0;color:rgba(255,255,255,.45);font-size:13px}.about-section{padding:52px 0;border-top:1px solid rgba(255,255,255,.12)}.about-section h2{font-size:clamp(30px,5vw,50px);max-width:780px;margin:0 0 22px}.about-copy{max-width:780px}.about-copy p{font-size:clamp(18px,2vw,21px);line-height:1.62}.about-quote{margin:32px 0 0;padding:25px 28px;border:1px solid rgba(206,241,108,.28);border-radius:22px;background:linear-gradient(135deg,rgba(206,241,108,.11),rgba(113,55,220,.08));font-size:clamp(22px,3vw,31px);line-height:1.28;letter-spacing:-.025em;color:#fff}.about-principles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:28px}.about-principle{padding:22px;border:1px solid rgba(255,255,255,.13);border-radius:20px;background:rgba(255,255,255,.045)}.about-principle b{display:block;margin-bottom:8px;font-size:18px}.about-principle p{font-size:15px;line-height:1.5;margin:0;color:rgba(255,255,255,.62)}.about-timeline{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:28px;counter-reset:about-step}.about-step{position:relative;padding:24px 20px 22px;border-radius:20px;background:#0b0b0b;border:1px solid rgba(255,255,255,.13)}.about-step:before{counter-increment:about-step;content:"0" counter(about-step);display:block;margin-bottom:22px;color:#cef16c;font-size:13px;font-weight:700;letter-spacing:.08em}.about-step strong{display:block;font-size:19px;line-height:1.22;margin-bottom:8px}.about-step span{color:rgba(255,255,255,.58);font-size:15px;line-height:1.5}.about-articles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:28px}.about-article{display:flex;flex-direction:column;min-height:220px;padding:22px;border:1px solid rgba(255,255,255,.14);border-radius:20px;background:rgba(255,255,255,.045);color:#fff;text-decoration:none;transition:border-color .2s,transform .2s}.about-article:hover{border-color:rgba(206,241,108,.5);transform:translateY(-2px)}.about-article small{color:#cef16c;text-transform:uppercase;letter-spacing:.08em;font-weight:700}.about-article strong{display:block;margin:18px 0;font-size:19px;line-height:1.32}.about-article span{margin-top:auto;color:rgba(255,255,255,.5);font-size:14px}.about-cta{display:flex;align-items:center;justify-content:space-between;gap:28px;margin:58px 0 18px;padding:30px;border-radius:24px;background:#cef16c;color:#080808}.about-cta h2{font-size:clamp(26px,4vw,40px);margin:0 0 8px}.about-cta p{margin:0;color:rgba(0,0,0,.7)}.about-cta .btn{flex:0 0 auto;margin:0;background:#080808;color:#fff}.about-footer{width:min(1040px,calc(100% - 36px));margin:auto}@media(max-width:760px){.about-hero{grid-template-columns:1fr;padding-top:38px}.about-hero-copy{order:1}.about-photo-wrap{order:2;max-width:520px}.about-principles,.about-timeline,.about-articles{grid-template-columns:1fr}.about-article{min-height:0}.about-cta{align-items:flex-start;flex-direction:column}.about-section{padding:40px 0}}@media(max-width:420px){.about-wrap,.about-footer{width:min(100% - 30px,1040px)}.about-hero h1{font-size:40px}.about-photo{border-radius:24px}.about-quote{padding:20px}.about-cta{padding:24px}}
.about-section{padding:64px 0}.about-section-label{margin:0 0 12px;color:#cef16c;font-size:12px;font-weight:750;letter-spacing:.12em;text-transform:uppercase}.about-section h2{font-size:clamp(32px,5vw,50px);line-height:1.02;letter-spacing:-.035em;margin-bottom:24px}.about-quote{position:relative;margin-top:36px;padding:28px 32px 28px 42px;border-color:rgba(206,241,108,.26)}.about-quote:before{content:"";position:absolute;left:22px;top:29px;bottom:29px;width:3px;border-radius:3px;background:#cef16c}.about-principles{gap:14px;margin-top:32px}.about-principle{position:relative;overflow:hidden;min-height:184px;padding:24px;border-radius:22px;background:linear-gradient(145deg,rgba(255,255,255,.065),rgba(255,255,255,.025))}.about-principle:after{content:"";position:absolute;right:-54px;bottom:-74px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle,rgba(206,241,108,.11),transparent 68%)}.about-principle-mark{display:block;margin-bottom:38px;color:#cef16c;font-size:12px;font-weight:750;letter-spacing:.1em}.about-principle b{margin-bottom:10px;font-size:19px;line-height:1.2}.about-principle p{position:relative;z-index:1;line-height:1.55}.about-timeline{position:relative;gap:22px;margin-top:34px}.about-timeline:before{content:"";position:absolute;left:17px;right:17px;top:17px;height:1px;background:linear-gradient(90deg,#cef16c,rgba(206,241,108,.34),rgba(255,255,255,.12))}.about-step{padding:0 22px 0 0;border:0;border-radius:0;background:transparent}.about-step:before{position:relative;z-index:1;display:grid;place-items:center;width:34px;height:34px;margin-bottom:24px;border:1px solid rgba(206,241,108,.56);border-radius:50%;background:#080808;font-size:11px;font-weight:750}.about-step strong{font-size:20px;margin-bottom:10px}.about-step span{line-height:1.55}.about-articles{gap:14px;margin-top:32px}.about-article{position:relative;min-height:244px;padding:24px;border-radius:22px;background:linear-gradient(150deg,rgba(113,55,220,.12),rgba(255,255,255,.035) 46%,rgba(255,255,255,.02));transition:border-color .2s,transform .2s,background .2s}.about-article:after{content:"↗";position:absolute;top:20px;right:22px;color:rgba(255,255,255,.42);font-size:20px}.about-article:hover{background:linear-gradient(150deg,rgba(113,55,220,.18),rgba(255,255,255,.055));transform:translateY(-3px)}.about-article strong{margin:42px 0 20px;line-height:1.34}.about-cta{margin-top:64px;padding:32px;border-radius:26px;box-shadow:0 24px 70px rgba(206,241,108,.12)}.about-cta h2{line-height:1.05;letter-spacing:-.035em}.about-cta .btn{transition:transform .2s}.about-cta .btn:hover{transform:translateY(-2px)}.about-main a:focus-visible,header a:focus-visible,footer a:focus-visible{outline:2px solid #cef16c;outline-offset:4px}@media(max-width:760px){.about-timeline{gap:0;margin-left:2px}.about-timeline:before{left:17px;right:auto;top:17px;bottom:24px;width:1px;height:auto;background:linear-gradient(#cef16c,rgba(206,241,108,.28),rgba(255,255,255,.1))}.about-step{padding:0 0 30px 58px}.about-step:before{position:absolute;left:0;top:0}.about-step:last-child{padding-bottom:0}.about-article{min-height:190px}.about-section{padding:48px 0}}@media(max-width:420px){.about-quote{padding:22px 24px 22px 36px}.about-quote:before{left:18px;top:23px;bottom:23px}}@media(prefers-reduced-motion:reduce){.about-article,.about-cta .btn{transition:none}}
.about-caption span{display:block}.about-caption span+span{margin-top:2px}
""".strip()

JS = r"""(function(){
  var METRIKA_ID=112705935;
  var CONSENT_KEY='kubysh_cookie_consent_v2';
  var metrikaStarted=false;

  function consent(){
    try{return localStorage.getItem(CONSENT_KEY)}catch(e){return null}
  }
  function setConsent(value){
    try{localStorage.setItem(CONSENT_KEY,value)}catch(e){}
  }
  function startMetrika(){
    if(metrikaStarted||!METRIKA_ID)return;
    metrikaStarted=true;
    window.ym=window.ym||function(){(window.ym.a=window.ym.a||[]).push(arguments)};
    window.ym.l=1*new Date();
    var s=document.createElement('script'),x=document.getElementsByTagName('script')[0];
    s.async=true;
    s.src='https://mc.yandex.ru/metrika/tag.js';
    x.parentNode.insertBefore(s,x);
    window.ym(METRIKA_ID,'init',{clickmap:true,trackLinks:true,accurateTrackBounce:true,webvisor:true});
  }
  function goal(name,params){
    if(metrikaStarted&&window.ym)window.ym(METRIKA_ID,'reachGoal',name,params);
  }
  function showConsent(){
    if(consent()||document.getElementById('cookieBar'))return;
    var bar=document.createElement('div');
    bar.className='cookie-bar';
    bar.id='cookieBar';
    bar.setAttribute('role','region');
    bar.setAttribute('aria-label','Согласие на использование cookie');
    bar.innerHTML='<p class="cookie-bar__text">Мы используем файлы cookie, в том числе для статистики посещений. Подробнее — в <a href="/privacy/">политике конфиденциальности</a>.</p><div class="cookie-bar__btns"><button type="button" class="cookie-bar__no" data-consent="no">Только необходимое</button><button type="button" class="cookie-bar__yes" data-consent="yes">Принять</button></div>';
    document.body.appendChild(bar);
    window.setTimeout(function(){bar.classList.add('cookie-bar--in')},30);
    bar.addEventListener('click',function(e){
      var button=e.target.closest&&e.target.closest('[data-consent]');
      if(!button)return;
      var value=button.getAttribute('data-consent');
      setConsent(value);
      if(value==='yes')startMetrika();
      bar.parentNode.removeChild(bar);
    });
  }

  if(location.search.indexOf('cookie=reset')>-1){
    try{localStorage.removeItem(CONSENT_KEY)}catch(e){}
  }
  if(consent()==='yes')startMetrika();

  document.addEventListener('DOMContentLoaded',function(){
    showConsent();
    savings();
    cushion();
  });

  document.addEventListener('click',function(e){
    var dl=e.target.closest&&e.target.closest('a.js-download');
    if(dl){goal('template_download',{page:location.pathname});return;}
    var link=e.target.closest&&e.target.closest('a.js-appstore');
    if(!link)return;
    var params={page:location.pathname};
    goal('appstore_click',params);
    goal('seo_appstore_click',params);
  },true);

  function n(id){var el=document.getElementById(id);return el?Number(String(el.value).replace(/[^0-9.,-]/g,'').replace(',','.'))||0:0}
  function money(v){return Math.max(0,Math.ceil(v)).toLocaleString('ru-RU')+' ₽'}
  function savings(){var o=document.getElementById('savings-output');if(!o)return;var target=n('target'),start=n('start'),months=Math.max(1,n('months'));o.value='Откладывать примерно '+money((target-start)/months)+' в месяц';o.textContent=o.value}
  function cushion(){var o=document.getElementById('cushion-output');if(!o)return;var spend=n('essential'),months=Math.max(1,n('cushion-months'));o.value='Ориентир: '+money(spend*months);o.textContent=o.value}
  function budget(){var o=document.getElementById('budget-output');if(!o)return;var free=n('b-income')-n('b-mandatory')-n('b-goals'),days=Math.max(1,n('b-days'));o.value=free<=0?'Обязательные платежи и цели больше дохода: пересоберите план':'На жизнь '+money(free)+', это '+money(free/days)+' в день';o.textContent=o.value}
  function rule(){var o=document.getElementById('rule-output');if(!o)return;var i=n('r-income');o.value='Нужды '+money(i*.5)+' · желания '+money(i*.3)+' · накопления '+money(i*.2);o.textContent=o.value}
  ['b-income','b-mandatory','b-goals','b-days'].forEach(function(id){var e=document.getElementById(id);if(e)e.addEventListener('input',budget)});
  ['r-income'].forEach(function(id){var e=document.getElementById(id);if(e)e.addEventListener('input',rule)});
  function deposit(){var o=document.getElementById('deposit-output');if(!o)return;var s=n('d-sum'),r=n('d-rate'),m=Math.max(1,n('d-months'));var inc=s*r/100*m/12;o.value='Доход примерно '+money(inc)+' за '+m+' мес., это '+money(inc/m)+' в месяц';o.textContent=o.value}
  ['d-sum','d-rate','d-months'].forEach(function(id){var e=document.getElementById(id);if(e)e.addEventListener('input',deposit)});
  budget();rule();deposit();
  ['target','start','months'].forEach(function(id){var e=document.getElementById(id);if(e)e.addEventListener('input',savings)});
  ['essential','cushion-months'].forEach(function(id){var e=document.getElementById(id);if(e)e.addEventListener('input',cushion)});
})();""".strip()

SOURCES = [
    ("Банк России: финансовая грамотность и защита потребителей", "https://cbr.ru/protection_rights/finprosvet/"),
    ("Финансовая культура Банка России: личный бюджет и накопления", "https://fincult.info/"),
]

PAGES = {
"kontrol-finansov": {
 "title":"Контроль финансов: как держать расходы и бюджет под контролем",
 "desc":"Практичная система контроля личных финансов: обязательные расходы, свободный остаток, цели и регулярная проверка без сложных таблиц.",
 "h1":"Как контролировать личные финансы без ежедневной бухгалтерии",
 "lead":"Контроль финансов — это не запрет на покупки. Это понятный ответ на три вопроса: сколько уже обязано уйти, сколько оптимально потратить сейчас и что изменится после покупки.",
 "answer":"Начните не с категорий, а с календаря денег: доход → обязательные платежи → цели → свободный остаток. Затем пересчитывайте остаток после каждой заметной траты.",
 "sections":[("Что именно контролировать",["До следующего дохода важнее всего видеть обязательные платежи с датами, текущий свободный остаток и цели, которые вы не хотите сдвигать.","Категории полезны для анализа, но сами по себе не отвечают, можно ли сегодня потратить 2 000 ₽ без последствий."]), ("Простая система из четырёх шагов",["Запишите ближайший доход и дату.","Вычтите аренду, кредиты, связь, подписки и другие обязательные платежи до этой даты.","Отдельно зарезервируйте сумму на финансовые цели.","Остаток считайте деньгами на повседневные траты и пересчитывайте после покупок."]), ("Когда нужен анализ расходов",["Если денег регулярно не хватает до зарплаты, сравните не отдельные покупки, а повторяющиеся группы расходов за несколько периодов. Ищите один-два крупных рычага, а не десятки мелких запретов."])],
 "faq":[("Как часто проверять бюджет?","Достаточно после крупных трат и при изменении обязательных платежей. Смысл контроля — держать план актуальным, а не увеличивать число проверок."),("Нужен ли доступ к банковскому счёту?","Нет. Для базового контроля достаточно вручную или по скриншоту обновлять фактические траты и остаток.")],
 "related":["tablica-dohodov-i-rashodov","planirovanie-byudzheta","prilozhenie-dlya-kontrolya-rashodov"]},
"analiz-rashodov": {
 "title":"Анализ расходов: как понять, куда уходят деньги",
 "desc":"Пошаговый анализ личных расходов: как найти повторяющиеся траты, сравнить периоды и выбрать изменения, которые реально влияют на бюджет.",
 "h1":"Как анализировать расходы и не утонуть в категориях",
 "lead":"Хороший анализ расходов заканчивается решением. Если после красивой диаграммы непонятно, что изменить в следующем месяце, она не выполнила задачу.",
 "answer":"Сначала сравните общий расход и 5–7 крупных групп за несколько периодов. Затем выберите максимум два изменения, которые дают заметный эффект без постоянного самоконтроля.",
 "sections":[("С чего начать",["Сведите фактические траты за одинаковые интервалы: например, три полных месяца. Разовые крупные покупки пометьте отдельно, чтобы они не маскировали обычный уровень расходов."]), ("Ищите структуру, а не виноватых",["Отдельно посмотрите жильё, транспорт, продукты, кафе, сервисы и прочие крупные группы. Рост одной категории может быть нормальным, если изменились обстоятельства."]), ("Переведите вывод в правило",["Вместо «меньше тратить» сформулируйте конкретное изменение: пересмотреть один тариф, заранее задать недельный лимит на кафе или перенести цель на реальную дату."])],
 "faq":[("Сколько категорий нужно?","Столько, чтобы видеть крупные причины изменений. Для большинства задач десятки микрокатегорий не обязательны."),("Как понять, что расход слишком большой?","Сравнивайте его с собственными обязательствами, доходом и целями. Универсальная доля подходит не всем.")],
 "related":["tablica-dohodov-i-rashodov","kak-ekonomit-dengi","kontrol-finansov"]},
"planirovanie-byudzheta": {
 "title":"Планирование бюджета на месяц: простой план от зарплаты до зарплаты",
 "desc":"Как составить личный или семейный бюджет на месяц: доходы, обязательные платежи, накопления, переменные траты и пересчёт после изменений.",
 "h1":"Как составить бюджет на месяц и не забыть про жизнь между таблицами",
 "lead":"Рабочий бюджет — не прогноз до рубля. Это порядок, в котором деньги получают задачи: обязательное, цели и только потом свободные траты.",
 "answer":"Составьте календарь доходов и обязательных платежей, зарезервируйте цели, а свободный остаток распределите на период до следующего дохода. При изменении факта пересчитайте план.",
 "sections":[("Личный бюджет",["Начните с денег, которые реально будут доступны в периоде, а не со средней зарплаты за год. Затем внесите платежи с датой и сумму на цели."]), ("Семейный бюджет",["Если расходы общие, удобнее сначала считать общий обязательный контур семьи, а уже затем личные суммы каждого. Важно заранее договориться, какие траты считаются общими."]), ("Почему бюджет ломается",["Чаще всего план устаревает после первой внеплановой покупки. Не пытайтесь сохранить первоначальные цифры — пересчитайте остаток и следующие решения."])],
 "faq":[("Нужно ли планировать весь месяц, если зарплата два раза?","Лучше строить периоды между фактическими поступлениями денег. Так обязательства и свободный остаток видны точнее."),("Как учесть нерегулярный доход?","Планируйте только уже полученную или достаточно надёжно ожидаемую сумму и не занимайте будущий доход заранее.")],
 "related":["kak-raspredelit-zarplatu","kontrol-finansov","planirovshchik-byudzheta"]},
"kak-raspredelit-zarplatu": {
 "title":"Как распределить зарплату на месяц: обязательное, цели и свободные деньги",
 "desc":"Понятный способ распределить зарплату: сначала платежи до следующего дохода, затем накопления и только после этого доступная сумма на жизнь.",
 "h1":"Как распределить зарплату, чтобы не занимать у себя из будущего",
 "lead":"Проценты вроде 50/30/20 удобны как ориентир, но реальный план начинается с ваших дат и сумм. Аренда и кредит не становятся меньше только потому, что не вписались в универсальную схему.",
 "answer":"В день дохода зарезервируйте обязательные платежи до следующего поступления, затем сумму на важные цели. Остаток — это бюджет повседневных решений на этот период.",
 "sections":[("Шаг 1. Защитите обязательное",["Соберите все платежи с датой до следующей зарплаты. Эти деньги лучше мысленно исключить из доступного остатка сразу."]), ("Шаг 2. Заплатите будущему себе",["Определите реалистичную сумму на подушку или цель. Если она постоянно заставляет занимать до зарплаты, план нужно уменьшить, а не скрывать кассовый разрыв."]), ("Шаг 3. Разделите свободный остаток",["Можно использовать дневной или недельный ориентир. После крупной покупки пересчитайте остаток на оставшиеся дни."])],
 "faq":[("Работает ли правило 50/30/20?","Это ориентир, а не обязательный норматив. При высокой аренде, долгах или нестабильном доходе фактическая структура будет другой."),("Когда откладывать на цели?","Лучше резервировать сумму сразу после дохода, но только в размере, который не создаёт новый долг до следующего поступления.")],
 "related":["planirovanie-byudzheta","kak-kopit-dengi","skolko-mozhno-tratit"]},
"kak-ekonomit-dengi": {
 "title":"Как экономить деньги без постоянных запретов",
 "desc":"Как научиться экономить и меньше тратить: найти крупные повторяющиеся расходы, задать ориентир и сохранить важные покупки в бюджете.",
 "h1":"Как меньше тратить и не превратить экономию в наказание",
 "lead":"Экономия работает дольше, когда убирает автоматические лишние расходы, а не требует каждый день побеждать себя возле кофейни.",
 "answer":"Ищите повторяющиеся расходы с заметной суммой, меняйте один-два правила за раз и заранее оставляйте деньги на то, от чего не хотите отказываться.",
 "sections":[("Начните с крупных рычагов",["Проверьте тарифы, подписки, доставку, транспорт и привычные сценарии покупок. Один повторяющийся расход часто важнее десятка разовых мелочей."]), ("Сделайте ограничение видимым",["Недельный ориентир проще контролировать, чем абстрактное «буду тратить меньше». Он должен учитывать уже зарезервированные обязательства."]), ("Не экономьте за счёт будущего",["Если сокращение трат ведёт к тому, что позже приходится закрывать базовые расходы кредитом, такая экономия неустойчива."])],
 "faq":[("С чего начать экономить?","С анализа повторяющихся крупных трат и расходов, которые почти не дают ценности. Не обязательно начинать с самых частых мелких покупок."),("Как экономить, если доход небольшой?","Сначала защитите базовые обязательства и избегайте советов с фиксированными процентами. При маленьком остатке задача может быть не в сокращении, а в предотвращении кассовых разрывов.")],
 "related":["analiz-rashodov","kak-raspredelit-zarplatu","kak-kopit-dengi"]},
"kak-kopit-dengi": {
 "title":"Как копить деньги: план накоплений, который учитывает обычные траты",
 "desc":"Как начать копить деньги на цель: определить сумму и срок, посчитать взнос, проверить нагрузку на бюджет и корректировать план без чувства провала.",
 "h1":"Как копить деньги, когда жизнь продолжает стоить денег",
 "lead":"Накопление становится планом, когда у цели есть сумма, срок и посильный регулярный взнос. Всё остальное — пожелание, которое первым проигрывает неожиданной покупке.",
 "answer":"Определите цель и срок, разделите недостающую сумму на число периодов и проверьте, остаётся ли после взноса достаточно на обязательные и повседневные расходы.",
 "sections":[("Сделайте цель измеримой",["Формулировка «копить больше» не даёт действия. Нужны сумма, текущий остаток и желаемая дата."]), ("Проверьте темп",["Если требуемый ежемесячный взнос ломает бюджет, меняйте срок или сумму цели до начала накопления. Нереалистичный план не становится дисциплиной от того, что записан в приложении."]), ("Отделите цель от подушки",["Резерв на непредвиденные базовые расходы и покупка на конкретную дату решают разные задачи. Не стоит считать одни и те же деньги одновременно и подушкой, и первоначальным взносом."])],
 "faq":[("Как начать копить с нуля?","Выберите одну небольшую понятную цель и посильный автоматический или регулярный взнос. Сначала важнее повторяемость, чем максимальная сумма."),("Что делать, если пришлось взять деньги из накоплений?","Обновите фактический остаток и пересчитайте срок или следующий взнос. Это изменение плана, а не причина перестать копить.")],
 "related":["kalkulyator-nakopleniy","finansovye-celi","finansovaya-podushka"]},
"finansovye-celi": {
 "title":"Финансовые цели: как поставить срок и не конфликтовать с бюджетом",
 "desc":"Как превратить финансовую цель в план: сумма, срок, приоритет, регулярный взнос и пересчёт при изменениях доходов или расходов.",
 "h1":"Финансовые цели, которые помещаются в реальную жизнь",
 "lead":"Цель конкурирует не с силой воли, а с другими задачами денег. Поэтому ей нужен приоритет и понятный взнос, который не уничтожает бюджет до зарплаты.",
 "answer":"Для каждой цели задайте сумму, дату и текущий накопленный остаток. Затем посчитайте взнос и сравните несколько целей по приоритету вместо попытки финансировать все одинаково.",
 "sections":[("Одна цель — три числа",["Целевая сумма, дата и уже накопленное. Этого достаточно, чтобы увидеть требуемый темп и понять, реалистичен ли он."]), ("Приоритет важнее количества",["Если одновременно копить на отпуск, машину и подушку одинаковыми долями, ни одна цель может не двигаться заметно. Расставьте порядок и минимальные взносы."]), ("Пересмотр — часть плана",["Изменение срока после падения дохода или роста обязательных расходов — нормальная финансовая корректировка, а не провал."])],
 "faq":[("Сколько финансовых целей вести одновременно?","Столько, сколько можно финансировать без кассового разрыва. Практически проще видеть несколько приоритетов, чем длинный список без движения."),("Нужно ли учитывать инфляцию?","Для долгих целей полезно периодически пересматривать целевую сумму по фактической цене нужной покупки. Необязательно угадывать точный процент на годы вперёд.")],
 "related":["kak-kopit-dengi","kalkulyator-nakopleniy","kak-nakopit-na-kvartiru"]},
"kalkulyator-nakopleniy": {
 "title":"Калькулятор накоплений: сколько откладывать в месяц на цель",
 "desc":"Калькулятор накоплений: цель, уже накопленная сумма и срок. Покажет простой ежемесячный взнос без предположений о доходности.",
 "h1":"Калькулятор накоплений на цель",
 "lead":"Введите сумму цели, сколько уже есть и число месяцев. Калькулятор покажет базовый взнос без учёта процентов и инвестиционной доходности — только прозрачная арифметика.",
 "answer":"Формула: (целевая сумма − уже накоплено) ÷ число месяцев. Если результат не помещается в бюджет, меняйте срок или размер цели.",
 "tool":"savings",
 "sections":[("Как читать результат",["Это не прогноз инвестиционной доходности и не обещание результата. Это минимальная арифметическая скорость накопления при равных взносах."]), ("Проверьте бюджет до старта",["Сумма взноса должна оставлять деньги на обязательные платежи и нормальные повседневные расходы. Иначе план будет регулярно срываться."])],
 "faq":[("Учитывает ли калькулятор проценты?","Нет. Специально: результат не зависит от предположений о ставке или доходности и показывает только нужный собственный взнос."),("Что если срок не целое число месяцев?","Возьмите ближайшее удобное число периодов и пересчитайте план при приближении к цели.")],
 "related":["kak-kopit-dengi","finansovye-celi","kak-nakopit-na-kvartiru"]},
"kalkulyator-finansovoy-podushki": {
 "title":"Калькулятор финансовой подушки: размер резерва по вашим расходам",
 "desc":"Калькулятор финансовой подушки: укажите обязательные расходы и число месяцев резерва, чтобы получить ориентир суммы без универсальных процентов от дохода.",
 "h1":"Калькулятор размера финансовой подушки",
 "lead":"Размер резерва логичнее считать от необходимых расходов, а не от зарплаты: именно эти траты придётся продолжать при временном падении дохода.",
 "answer":"Укажите обязательные расходы за месяц и желаемое число месяцев автономности. Получившаяся сумма — ориентир, который стоит адаптировать к стабильности дохода и семейной ситуации.",
 "tool":"cushion",
 "sections":[("Что включать в обязательные расходы",["Жильё, базовые продукты, лекарства, транспорт, связь, обязательные платежи по долгам и другие расходы, которые нельзя быстро убрать."]), ("Почему нет одного правильного числа месяцев",["Риск потери дохода, число источников дохода, наличие иждивенцев и доступность страховок различаются. Калькулятор поэтому позволяет выбрать горизонт самостоятельно."])],
 "faq":[("Подушка и накопления на отпуск — одно и то же?","Нет. Подушка нужна для непредвиденного падения дохода или обязательных расходов, а отпуск — плановая цель с датой."),("Где хранить подушку?","Критерии резерва — доступность и низкий риск потери средств. Конкретный финансовый продукт зависит от вашей ситуации и условий организаций.")],
 "related":["finansovaya-podushka","kak-kopit-dengi","finansovyy-stress"]},
"kak-nakopit-na-kvartiru": {
 "title":"Как накопить на квартиру: план первоначального взноса без магических процентов",
 "desc":"Как составить план накопления на квартиру или первоначальный взнос: целевая сумма, срок, ежемесячный взнос, резерв и контроль прогресса.",
 "h1":"Как накопить на квартиру: превратить большую сумму в понятный маршрут",
 "lead":"Большая цель становится управляемой, когда отделена от подушки и разбита на регулярный взнос. Начните с фактической цены цели, а не с процента от зарплаты.",
 "answer":"Определите сумму собственного взноса и сопутствующих расходов, вычтите уже накопленное, задайте срок и посчитайте требуемый ежемесячный темп. Затем проверьте его на вашем бюджете.",
 "sections":[("Считайте всю цель",["Кроме самого взноса могут быть расходы на переезд, оформление, ремонт и базовое обустройство. Необязательно угадывать их точно, но лучше иметь отдельный резерв."]), ("Не отдавайте подушку целиком",["После крупной покупки доходы и обязательства никуда не исчезают. Если весь резерв превращается в взнос, любой сбой после сделки становится дорогим."]), ("Пересматривайте цену",["Для цели на несколько лет полезно периодически обновлять фактическую стоимость подходящих вариантов и целевую сумму, а не держаться за старую цифру."])],
 "faq":[("С чего начать накопление на квартиру?","С определения конкретной суммы собственного капитала и срока. После этого становится виден требуемый взнос и можно оценить реалистичность плана."),("Стоит ли копить одновременно на ремонт?","Если ремонт почти неизбежен, лучше учитывать его как отдельную подцель, чтобы после покупки не финансировать всё из аварийного резерва.")],
 "related":["kalkulyator-nakopleniy","finansovye-celi","finansovaya-podushka"]},
"kak-nakopit-na-mashinu": {
 "title":"Как накопить на машину: сумма, срок и ежемесячный план",
 "desc":"План накопления на автомобиль: как учесть стоимость покупки, стартовые расходы, текущие накопления и реальный ежемесячный взнос.",
 "h1":"Как накопить на машину и не забыть о расходах после покупки",
 "lead":"Цена автомобиля — не вся цель. Страхование, регистрация, обслуживание и сезонные расходы появляются сразу после покупки, поэтому резерв лучше заложить заранее.",
 "answer":"Выберите реалистичную цену машины, добавьте стартовый резерв, вычтите уже накопленное и разделите остаток на срок. Затем сравните взнос со свободным остатком бюджета.",
 "sections":[("Соберите целевую сумму",["Отдельно запишите цену автомобиля и расходы первого периода. Это помогает не потратить весь капитал в день покупки."]), ("Сравнивайте сценарии",["Посчитайте два-три срока: например, быстрее с большим взносом и спокойнее с меньшим. Решение становится понятнее, когда видно цену каждого сценария в месяц."]), ("После покупки бюджет изменится",["Транспортные расходы не заканчиваются на цене автомобиля. Проверьте, как регулярные траты впишутся в обычный месяц."])],
 "faq":[("Нужно ли учитывать продажу текущей машины?","Да, но консервативно: используйте сумму, которую реально ожидаете получить, и обновите расчёт после продажи."),("Кредит или накопление?","Это уже индивидуальное финансовое решение с ценой кредита и рисками. Эта страница помогает посчитать собственный капитал и темп накопления, а не выбрать кредит.")],
 "related":["kalkulyator-nakopleniy","kak-kopit-dengi","planirovanie-byudzheta"]},
"kak-nakopit-na-otpusk": {
 "title":"Как накопить на отпуск: бюджет поездки и взнос по месяцам",
 "desc":"Как накопить на отпуск без кассового разрыва: посчитать полный бюджет поездки, срок, ежемесячный взнос и запас на изменение цены.",
 "h1":"Как накопить на отпуск заранее, а не оплачивать его после возвращения",
 "lead":"У отпуска есть дата, поэтому это удобная финансовая цель: можно посчитать темп заранее и увидеть, нужно ли менять бюджет поездки или срок накопления.",
 "answer":"Сложите транспорт, жильё, ежедневные траты, страховку и запас; вычтите уже накопленное и разделите остаток на количество месяцев до поездки.",
 "sections":[("Считайте полную поездку",["Билеты и отель — только часть стоимости. Добавьте питание, местный транспорт, связь, страховку и разумный запас."]), ("Резервируйте постепенно",["Регулярный взнос снижает вероятность, что отпуск конкурирует с арендой и другими обязательствами в одном месяце."]), ("Обновляйте бюджет",["Если билеты или курс валют заметно изменились, пересчитайте цель сразу, а не в последнюю неделю."])],
 "faq":[("Сколько закладывать на непредвиденное?","Универсального процента нет. Добавьте отдельный резерв, исходя из неопределённости цен и возможности быстро изменить поездку."),("Можно ли использовать подушку на отпуск?","По смыслу лучше разделять: отпуск — плановая цель, а подушка нужна для непредвиденных базовых проблем.")],
 "related":["kalkulyator-nakopleniy","finansovye-celi","kak-ekonomit-dengi"]},
"kak-nakopit-na-telefon": {
 "title":"Как накопить на телефон: быстрый план без рассрочки",
 "desc":"Как посчитать накопление на новый телефон: выбрать бюджет покупки, срок и еженедельный или ежемесячный взнос без ущерба обязательным расходам.",
 "h1":"Как накопить на телефон и понять, сколько откладывать",
 "lead":"Небольшую по сравнению с квартирой цель удобно использовать как тренировку финансового планирования: сумма понятна, срок короткий, результат легко проверяется.",
 "answer":"Задайте максимальный бюджет покупки, вычтите уже накопленное и разделите остаток на число недель или месяцев. Не увеличивайте взнос за счёт обязательных платежей.",
 "sections":[("Ограничьте бюджет до выбора модели",["Сначала определите сумму, которую готовы направить на покупку, и только потом сравнивайте устройства. Иначе цель растёт вместе с витриной."]), ("Сделайте короткий график",["Для короткой цели недельный взнос иногда нагляднее месячного. Главное — чтобы общий темп совпадал с датой покупки."]), ("Оставьте место обычным тратам",["Если цель требует отказаться от базовых расходов или залезать в долг к концу месяца, увеличьте срок."])],
 "faq":[("Что делать со старым телефоном?","Если планируете продать его, добавляйте ожидаемую сумму в расчёт консервативно и окончательно пересчитайте цель после продажи."),("Стоит ли брать рассрочку вместо накопления?","Это зависит от условий договора и вашего бюджета. Здесь считается только сценарий накопления собственных денег.")],
 "related":["kalkulyator-nakopleniy","kak-kopit-dengi","kak-ekonomit-dengi"]},
"kak-nakopit-na-svadbu": {
 "title":"Как накопить на свадьбу: план бюджета и взносов до даты",
 "desc":"Как накопить на свадьбу: определить бюджет, разделить обязательные и желательные расходы, посчитать регулярный взнос и запас до даты события.",
 "h1":"Как накопить на свадьбу без финансового похмелья после праздника",
 "lead":"У свадьбы фиксированная дата и много переменных расходов. Поэтому полезно разделить «обязательно» и «хочется», чтобы цель не росла незаметно по мере подготовки.",
 "answer":"Соберите базовый бюджет, добавьте резерв, вычтите уже накопленное и разделите остаток на месяцы до даты. Все новые идеи добавляйте в смету вместе с источником денег.",
 "sections":[("Разделите бюджет на уровни",["Сначала обязательная часть: площадка, документы, базовая логистика. Затем желательные элементы, которые можно менять без срыва события."]), ("Синхронизируйте общий план",["Если копят двое, договоритесь о суммах и датах взносов. Общая цель без понятной ответственности часто превращается в расчёт «кто сколько уже потратил» после факта."]), ("Не считайте подарки источником оплаты",["Подарки неизвестны до события, поэтому безопаснее не финансировать ими уже заключённые обязательства."])],
 "faq":[("Как сократить бюджет свадьбы?","Сравнивайте не мелочи, а крупные блоки сметы и количество гостей: именно они обычно сильнее всего меняют итоговую сумму."),("Нужен ли отдельный резерв?","Полезно оставить запас на изменения цены и мелкие расходы последних недель, но его размер зависит от конкретной сметы.")],
 "related":["kalkulyator-nakopleniy","finansovye-celi","planirovanie-byudzheta"]},
"prilozhenie-dlya-kontrolya-rashodov": {
 "title":"Приложение для контроля расходов: что должно помогать, а не отвлекать",
 "desc":"Как выбрать приложение для контроля расходов и бюджета: быстрый ввод, обязательные платежи, план до зарплаты, цели и понятный пересчёт после покупок.",
 "h1":"Как выбрать приложение для контроля расходов и бюджета",
 "lead":"Лучший финансовый трекер — не тот, где больше графиков, а тот, который помогает принять следующее решение и не требует поддерживать идеальную бухгалтерию.",
 "answer":"Проверьте четыре вещи: насколько быстро вносится факт, видны ли обязательные платежи, пересчитывается ли доступная сумма после трат и можно ли держать цели отдельно от свободных денег.",
 "sections":[("Учёт — только первый слой",["Категории показывают прошлое. Для повседневного решения важнее связать факт с тем, сколько осталось до следующего дохода и какие платежи ещё впереди."]), ("Автоматизация не обязана означать доступ к банку",["Некоторым удобна банковская синхронизация, другим — ручной ввод или распознавание скриншота. Выбирайте способ, который не вызывает недоверия и реально будет использоваться."]), ("Что делает Кубыш",["Кубыш строит маршрут между получками: учитывает обязательные платежи и цели, показывает сумму на сегодня и пересчитывает её после новых трат. Банковский доступ для базового сценария не нужен."])],
 "faq":[("Нужен ли финансовому приложению доступ ко всем счетам?","Не обязательно. Ручной ввод или импорт факта может быть достаточен, если вам важнее план до следующего дохода, а не автоматическая полная выписка."),("Чем планировщик отличается от учёта расходов?","Учёт фиксирует прошлое; планировщик связывает будущие доходы, обязательства и цели с доступной суммой на текущие решения.")],
 "related":["kontrol-finansov","planirovshchik-byudzheta","tablica-dohodov-i-rashodov"]},
"planirovshchik-byudzheta": {
 "title":"Планировщик бюджета: как выбрать систему для личных финансов",
 "desc":"Планировщик бюджета должен связывать доходы, обязательные платежи, цели и фактические траты. Чек-лист функций и простой способ начать.",
 "h1":"Планировщик бюджета, который не устаревает после первой покупки",
 "lead":"Статичный бюджет быстро расходится с реальностью. Полезный планировщик должен не хранить первоначальный план как музейный экспонат, а пересчитывать следующие решения после факта.",
 "answer":"Ищите систему, где есть даты доходов и обязательных платежей, цели, фактические траты и автоматический пересчёт свободного остатка на оставшийся период.",
 "sections":[("Что должно быть в основе",["Календарь денежных событий важнее длинного списка категорий: когда придёт доход, когда спишется обязательное, сколько уже зарезервировано на цели."]), ("Как начать за 15 минут",["Добавьте ближайший доход, 5–10 обязательных платежей и одну главную цель. После этого уже можно считать реальный свободный остаток, а детализацию наращивать позже."]), ("Не делайте второй проект из бюджета",["Если система требует часов поддержки каждую неделю, она конкурирует с задачей, которую должна облегчать. Упрощайте ввод до устойчивого уровня."])],
 "faq":[("Нужен ли Excel?","Таблица подходит, если вам комфортно пересчитывать её вручную. Приложение полезнее, когда важно обновлять план сразу после фактических трат."),("Что важнее: категории или календарь?","Для ответа «хватит ли до зарплаты» календарь обязательных платежей и доходов обычно важнее подробной категоризации прошлого.")],
 "related":["planirovanie-byudzheta","prilozhenie-dlya-kontrolya-rashodov","kontrol-finansov"]},
"finansovyy-stress": {
 "title":"Финансовый стресс: как вернуть ощущение контроля над деньгами",
 "desc":"Практические шаги при финансовом стрессе: собрать обязательства, увидеть ближайший горизонт, отделить факты от неопределённости и составить короткий план.",
 "h1":"Что делать, когда деньги постоянно держат в напряжении",
 "lead":"Финансовый стресс часто усиливается не только из-за суммы денег, но и из-за неопределённости: непонятно, что уже обязательно, сколько свободно и какой платёж следующий.",
 "answer":"Сузьте горизонт до следующего дохода: выпишите доступные деньги, обязательные платежи и даты. Сначала восстановите видимость ближайшего периода, а уже потом решайте долгие цели.",
 "sections":[("Уберите неизвестные из ближайших недель",["Список обязательных платежей и реального остатка не решает все проблемы, но превращает часть тревоги в конкретные задачи с датами."]), ("Разделите срочное и важное",["Просрочка обязательного платежа и желание быстрее накопить на цель — разные приоритеты. При дефиците сначала защищайте базовые обязательства."]), ("Когда нужна помощь",["Если долги растут, есть риск пропустить платежи или тревога заметно мешает повседневной жизни, стоит обратиться за персональной помощью к подходящему специалисту. Общая статья не заменяет консультацию."])],
 "faq":[("Поможет ли бюджет убрать тревогу?","Он не лечит тревожное состояние, но может снизить неопределённость: видно ближайшие обязательства и доступный остаток."),("Что делать, если расходов больше дохода?","Сначала зафиксировать дефицит без самообмана, расставить обязательства по срочности и искать крупные изменения доходов/расходов. Для долговых решений лучше получить персональную консультацию.")],
 "related":["kontrol-finansov","planirovanie-byudzheta","finansovaya-podushka"]},
}

# A single month-budget page covers the closely related "личный бюджет" and
# "семейный бюджет" formulations without creating near-duplicate doorways.
PAGES["byudzhet-na-mesyats"] = {
 "title":"Личный и семейный бюджет на месяц: пример структуры",
 "desc":"Как спланировать личный или семейный бюджет на месяц: общий доход, обязательные расходы, цели, личные суммы и свободный остаток.",
 "h1":"Личный и семейный бюджет на месяц: одна структура, разные договорённости",
 "lead":"Формула бюджета одинаковая: доступные доходы минус обязательства и цели. В семье добавляется ещё один слой — договорённость, какие деньги и расходы общие.",
 "answer":"Сведите доходы периода, внесите общие обязательные платежи, зафиксируйте цели и только затем определите свободный остаток и личные суммы каждого.",
 "sections":[("Личный бюджет",["Работайте с периодом между доходами: так не придётся искусственно растягивать деньги на календарный месяц, если поступления идут в другие даты."]), ("Семейный бюджет",["Сначала договоритесь о принципе: общий котёл, пропорциональные взносы или фиксированные зоны ответственности. Самая точная таблица не заменит эту договорённость."]), ("Обновляйте после факта",["Покупка, перенос платежа или изменение дохода должны менять остаток. Бюджет полезен как живая модель, а не как обещание самому себе первого числа."])],
 "faq":[("Нужно ли объединять все деньги в семье?","Нет. Важно не конкретное устройство счетов, а чтобы общие обязательства и правила их финансирования были прозрачны обоим."),("Что делать с нерегулярными расходами?","Заранее создавать для крупных предсказуемых расходов отдельные цели/резервы и не считать эти деньги свободными.")],
 "related":["planirovanie-byudzheta","kak-raspredelit-zarplatu","kontrol-finansov"]}


PAGES["prilozhenie-kopilka"] = {
 "published":"2026-10-05", "modified":"2026-10-05",
 "title":"Приложение-копилка для iPhone: сумма в месяц и дата для каждой цели",
 "desc":"Приложение-копилка для iPhone: несколько целей на одном счете, сумма в месяц и дата для каждой, подбор вкладов под сроки целей. Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами.",
 "h1":"Приложение-копилка для iPhone, которое показывает, когда вы накопите",
 "lead":"Обычная копилка хранит деньги. Хорошая показывает, сколько откладывать с каждой зарплаты и когда цель станет реальной. Разбираем, что должно уметь приложение-копилка и как копить на несколько целей сразу.",
 "answer":"Выбирайте копилку, которая считает от вашей зарплаты, а не просто складывает суммы. Она должна показывать взнос в месяц, дату для каждой цели и что станет с целями после крупной покупки.",
 "app":{"title":"Кубыш: копилка, которая считает за вас","img":"goals-1-7.webp","alt":"Цели в Кубыше: накоплено, сумма в месяц и дата для каждой цели",
        "points":["Несколько целей на одном счете: подушка, отпуск, телефон, машина","Сумма в месяц и дата для каждой цели","С каждой получки Кубыш предлагает, сколько отложить, и показывает бюджет на день","Подбирает выгодные вклады и накопительные счета под сроки целей","Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами"]},
 "tool":"savings",
 "sections":[
  ("Чем приложение-копилка отличается от копилки в банке",["Банковские копилки обычно работают по одному правилу: округляют покупки или переводят процент от поступлений. Деньги копятся, но непонятно, на что они и к какой дате их хватит.","Приложение-копилка работает от цели. Вы задаете сумму и срок, а оно считает, сколько откладывать с каждой зарплаты и успеваете ли вы. Эти два подхода не мешают друг другу: деньги могут лежать в банке, а план держит приложение."]),
  ("Что должно уметь приложение-копилка",["Считать от зарплаты. Если зарплата приходит 10-го и 25-го, план должен строиться по этим датам, а не по календарному месяцу.","Держать несколько целей сразу и говорить, какая идет первой. Иначе подушка, отпуск и новый телефон спорят за одни и те же деньги.","Показывать дату. Сумма «накоплено 40%» мотивирует слабее, чем «отпуск будет в июле, если откладывать 6 000 в месяц».","Пересчитывать после покупок. Крупная трата сдвигает цели, и об этом лучше узнать до покупки, а не через месяц.","Не требовать доступ к банку. Для копилки хватает суммы зарплаты, обязательных платежей и целей."]),
  ("Пример: две цели с зарплаты 80 000 ₽",["Обязательные платежи (аренда, связь, кредит) занимают 35 000 ₽. На жизнь до следующей получки оставляем 30 000 ₽. На цели остается 15 000 ₽ в месяц.","Подушка безопасности на 180 000 ₽ идет первой: 9 000 ₽ в месяц, наберется за 20 месяцев. Отпуск на 90 000 ₽ получает оставшиеся 6 000 ₽ в месяц и будет готов через 15 месяцев.","Если в этом месяце пришлось потратить больше, план сдвигает дату, а не ломается. Видно, на сколько отложится отпуск и что можно сделать, чтобы успеть."]),
  ("Шаги: как начать копить в Кубыше",["Укажите даты и суммы зарплаты и аванса.","Добавьте обязательные платежи: аренду, кредиты, подписки.","Создайте цели с суммой и сроком, Кубыш посчитает взнос в месяц и дату.","С каждой получки откладывайте сумму, которую предлагает план.","Перед крупной покупкой проверьте, как она сдвинет цели."]),
  ("Где хранить накопленное",["Деньги на цели удобнее держать отдельно от карты для трат: на накопительном счете или вкладе, срок которого совпадает со сроком цели. Кубыш подбирает вклады и накопительные счета под сроки ваших целей и показывает, сколько они принесут в месяц. Счет он не открывает и деньги не переводит, это решение остается за вами."]),
  ("Кому подойдет Кубыш",["Тем, кто получает зарплату, с авансом и премиями или без них, и пользуется iPhone. При нерегулярном доходе план будет неточным, версии для Android пока нет."])],
 "faq":[("Есть ли бесплатное приложение-копилка?","В Кубыше первый период до получки бесплатный. Дальше подписка, цена указана на странице приложения в App Store."),
        ("Можно ли копить на несколько целей сразу?","Да. Цели идут по приоритету: сначала самая важная, потом следующая. Для каждой видна сумма в месяц и дата."),
        ("Можно ли подключить банк?","Да, по желанию: Сбер, Т-Банк, Яндекс Банк, Альфа-Банк и Озон Банк. Входите вы сами на странице банка, деньги Кубыш не переводит. Если вашего банка в списке нет, траты записываются из пушей и СМС о покупках, это настраивается один раз. Еще можно отправить скриншот, Кубыш сам разложит траты по категориям."),
        ("Чем Кубыш отличается от копилки в банке?","Банковская копилка откладывает деньги по правилу. Кубыш планирует: считает, сколько откладывать с каждой зарплаты, и показывает, когда вы дойдете до каждой цели. Их можно использовать вместе."),
        ("Где хранятся деньги?","В вашем банке. Кубыш не хранит и не переводит деньги, он держит план и подбирает вклады под сроки целей.")],
 "related":["kalkulyator-nakopleniy","finansovye-celi","finansovaya-podushka"]}


PAGES["tablica-dohodov-i-rashodov"] = {
 "published":"2026-10-05", "modified":"2026-10-05",
 "title":"Таблица доходов и расходов: скачать шаблон Excel для личного бюджета",
 "desc":"Шаблон таблицы доходов и расходов на месяц: доходы, обязательные платежи, цели и бюджет на день. Excel и Google Таблицы, пример на зарплату 80 000 ₽.",
 "h1":"Таблица доходов и расходов: шаблон для личного бюджета от получки до получки",
 "lead":"Таблица доходов и расходов полезна, только если отвечает на вопрос «сколько можно тратить сегодня». Ниже готовый шаблон Excel, пример заполнения и правила, которые не дают бросить таблицу через месяц.",
 "answer":"Ведите таблицу от получки до получки, а не по календарю. Доходы минус обязательные платежи минус взносы на цели дают деньги на жизнь. Деньги на жизнь, деленные на дни до следующей зарплаты, дают бюджет на день. Траты записывайте каждый день и сравнивайте с этим бюджетом.",
 "tool":"budget-template",
 "app":{"title":"Не хотите заполнять руками?","img":"screenshot-1-7.webp","alt":"Внесение трат скриншотом из банка в Кубыше",
        "points":["Траты одним скриншотом из любого банка, категории расставляются сами","Бюджет на день и запас в днях до получки пересчитываются после каждой траты","Цели с суммой в месяц и датой, как в шаблоне, только без формул","Утром и вечером короткий план в уведомлении"]},
 "sections":[
  ("Из чего состоит таблица доходов и расходов",[
   "Хорошая таблица отвечает не на вопрос «куда ушли деньги», а на вопрос «сколько еще оптимально потратить». Для этого в ней пять блоков, и порядок важен.",
   "Доходы за период. Аванс, зарплата, премия, подработка. Каждый доход с датой: если зарплата приходит дважды в месяц, это два разных поступления, и деньги между ними нужно растянуть до следующего.",
   "Обязательные платежи. Аренда или ипотека, кредиты, связь, подписки, проездной. Это деньги, которые уйдут в любом случае, поэтому их вычитают первыми, до любых трат.",
   "Цели. Подушка безопасности, отпуск, крупная покупка. Сумму на цели откладывают в день получки. Если откладывать «что останется в конце месяца», обычно не остается ничего.",
   "Деньги на жизнь и бюджет на день. Это главная строка таблицы: доходы минус обязательные минус цели, деленные на число дней до следующей зарплаты.",
   "Траты по факту. Дата, категория, сумма. Их сравнивают с бюджетом на день, а раз в период смотрят, какие категории съели больше всего."]),
  ("Пример: зарплата 80 000 ₽ с авансом",[
   "Так выглядит заполненный шаблон для человека, который получает аванс 10-го и зарплату 25-го числа.",
   '<table class="data"><tr><th>Строка</th><th>Сумма</th></tr><tr><td>Аванс 10-го</td><td>32 000 ₽</td></tr><tr><td>Зарплата 25-го</td><td>48 000 ₽</td></tr><tr class="total"><td>Доходы за месяц</td><td>80 000 ₽</td></tr><tr><td>Аренда</td><td>25 000 ₽</td></tr><tr><td>Кредит</td><td>6 000 ₽</td></tr><tr><td>Связь, подписки, проездной</td><td>4 000 ₽</td></tr><tr class="total"><td>Обязательные платежи</td><td>35 000 ₽</td></tr><tr><td>Подушка безопасности</td><td>9 000 ₽</td></tr><tr><td>Отпуск</td><td>6 000 ₽</td></tr><tr class="total"><td>Отложить на цели</td><td>15 000 ₽</td></tr><tr class="total"><td>Деньги на жизнь</td><td>30 000 ₽</td></tr><tr class="total"><td>Бюджет на день (30 дней)</td><td>1 000 ₽</td></tr></table>',
   "Получается 1 000 ₽ в день на еду, кафе, такси, покупки и развлечения. Если в понедельник потрачено 2 500 ₽, бюджет на оставшиеся дни уменьшается, и это видно сразу, а не в конце месяца.",
   "Обратите внимание: цели стоят в таблице раньше трат. Это и есть главный прием. Сначала заплатить себе, потом жить на остаток."]),
  ("Шаги: как заполнить таблицу за 15 минут",[
   "Скачайте шаблон и откройте лист «Бюджет периода».",
   "Впишите доходы за месяц или за период до следующей получки с датами.",
   "Перечислите обязательные платежи. Возьмите выписку за прошлый месяц, чтобы ничего не забыть: подписки любят прятаться.",
   "Решите, сколько откладывать на цели. Начните с подушки безопасности, хотя бы 5–10% дохода.",
   "Укажите число дней до следующей получки. Таблица посчитает бюджет на день.",
   "Каждый вечер записывайте траты на листе «Траты». Остаток и доли по категориям посчитаются сами."]),
  ("Почему таблицу бросают через месяц",[
   "Самая частая причина: ручной ввод. Каждая покупка требует открыть файл, найти строку и вписать сумму. Через 2–3 недели пропущенные дни копятся, таблица перестает совпадать с реальностью, и ее закрывают.",
   "Вторая причина: таблица считает прошлое. Если в ней нет строки «бюджет на день», она показывает, куда ушли деньги, но не помогает решить, можно ли купить что-то сегодня.",
   "Третья причина: календарный месяц. Зарплата приходит 25-го, а таблица считает с 1-го. В итоге в начале месяца денег якобы много, а к 20-му числу внезапно мало.",
   "Шаблон выше решает вторую и третью проблему. Первую решает только автоматизация: например, приложение, куда траты вносятся скриншотом из банка."]),
  ("Excel, Google Таблицы или приложение",[
   "Excel и Numbers удобны на компьютере и позволяют настроить что угодно. Минус: на телефоне вносить траты неудобно, а тратим мы чаще с телефона.",
   "Google Таблицы открываются с любого устройства и синхронизируются. Шаблон загружается через Файл → Импорт. Минус тот же: ввод трат с телефона медленный.",
   "Приложение для бюджета берет на себя ввод и пересчет. Кубыш строит тот же план, что в шаблоне, только сам: доходы по датам получки, обязательные платежи, цели с датами и бюджет на день. Траты подтягиваются из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка, в других банках записываются из пушей и СМС или вносятся скриншотом.",
   "Начать можно с таблицы. Если через 2 недели вы все еще заполняете ее каждый день, отлично. Если нет, это сигнал перейти на приложение, а не винить себя."]),
  ("Как читать итоги периода",[
   "В конце периода посмотрите на три цифры. Отложили ли вы на цели всю запланированную сумму. Уложились ли в деньги на жизнь. Какие 2–3 категории заняли больше всего.",
   "Ищите один крупный рычаг, а не десять мелких запретов. Обычно это доставка еды, такси или подписки. Сократить одну такую категорию на треть проще, чем следить за каждой покупкой.",
   "Если денег на жизнь регулярно не хватает, проблема скорее в обязательных платежах или в слишком большой сумме на цели. Пересоберите план, а не урезайте еду."])],
 "faq":[
  ("Как вести таблицу доходов и расходов?","Раз в период заполните доходы, обязательные платежи и цели, а траты записывайте каждый день. Главная строка — бюджет на день: деньги на жизнь, деленные на дни до следующей зарплаты."),
  ("Как сделать таблицу доходов и расходов в Excel?","Проще всего скачать готовый шаблон выше: в нем настроены формулы итогов, бюджета на день и трат по категориям. Если делаете сами, начните с пяти блоков: доходы, обязательные, цели, деньги на жизнь, траты."),
  ("Есть ли шаблон для Google Таблиц?","Да, тот же файл. Откройте sheets.google.com, выберите Файл → Импорт → Загрузка и загрузите скачанный шаблон. Формулы сохранятся."),
  ("Вести таблицу за месяц или от зарплаты до зарплаты?","От зарплаты до зарплаты. Так бюджет на день совпадает с реальными деньгами на карте, а не с календарем."),
  ("Какие категории расходов выбрать?","Начните с 6–9: продукты, кафе и доставка, транспорт, дом, здоровье, одежда, развлечения, подарки, другое. Дробить сильнее имеет смысл, только если категория занимает больше 20% трат."),
  ("Сколько откладывать на цели?","Начните с 5–10% дохода на подушку безопасности, пока она не достигнет 3–6 месячных обязательных расходов. Потом добавляйте другие цели по приоритету."),
  ("Чем приложение лучше таблицы?","Приложение берет на себя ввод трат и пересчет. В Кубыше траты вносятся скриншотом из банка, а бюджет на день и прогноз по целям обновляются сами.")],
 "related":["byudzhet-na-mesyats","kak-raspredelit-zarplatu","prilozhenie-dlya-kontrolya-rashodov"]}


# --- Сильные страницы (план 23 -> 9, 05.10.2026) ---
PAGES['byudzhet-na-mesyats'] = {'published': '2026-09-15', 'modified': '2026-10-05', 'title': 'Бюджет на месяц: как составить и посчитать, пример на 60, 80 и 120 тысяч', 'desc': 'Как составить бюджет на месяц от зарплаты до зарплаты: доходы, обязательные платежи, цели и бюджет на день. Калькулятор, примеры на 60, 80 и 120 тысяч, шаблон.', 'h1': 'Бюджет на месяц: как составить план от зарплаты до зарплаты', 'lead': 'Бюджет на месяц нужен не для отчета, а чтобы каждый день знать, сколько оптимально потратить и хватит ли до зарплаты. Ниже формула, калькулятор, примеры на три уровня дохода и частые ошибки.', 'answer': 'Составьте бюджет от получки до получки: доходы за период минус обязательные платежи минус взносы на цели дают деньги на жизнь. Разделите их на число дней до следующей зарплаты, это ваш бюджет на день. Пересчитывайте его после крупных трат.', 'tool': 'budget', 'app': {'title': 'Кубыш ведет этот план сам', 'img': 'plan-1-7.webp', 'alt': 'План периода в Кубыше: обязательное, жизнь и накопления', 'points': ['План от получки до получки за 2 минуты', 'Бюджет на день и запас в днях до зарплаты', 'Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами', 'Цели с суммой в месяц и датой']}, 'sections': [('Почему считать от получки, а не с 1-го числа', ['Большинство получает деньги 2 раза в месяц: аванс и зарплату. Если вести бюджет по календарю, в начале месяца денег якобы много, а к 20-му их внезапно не хватает. Это не ошибка в тратах, а ошибка в периоде.', 'Правильный период для личного бюджета: от одной получки до следующей. Тогда сумма в плане совпадает с тем, что реально лежит на карте, а бюджет на день честный.']), ('Формула бюджета на месяц', ['Доходы за период. Аванс, зарплата, премии, подработка. Только то, что точно придет до следующей получки.', 'Обязательные платежи. Аренда или ипотека, кредиты, связь, подписки, проездной, коммунальные услуги. Их вычитают первыми, потому что они уйдут в любом случае.', 'Цели. Подушка безопасности, отпуск, крупная покупка. Сумму на цели переводят в день получки, а не «что останется».', 'Деньги на жизнь. Все, что осталось: еда, кафе, такси, одежда, развлечения. Это и есть пространство для решений.', 'Бюджет на день. Деньги на жизнь, деленные на дни до следующей зарплаты. Главная цифра, на которую смотрят перед покупкой.']), ('Примеры бюджета на 60, 80 и 120 тысяч', ['Цифры условные, но пропорции типичные для зарплаты с авансом. Сравните со своими.', '<table class="data"><tr><th>Строка</th><th>60 / 80 / 120 тыс.</th></tr><tr><td>Доход за месяц</td><td>60 000 / 80 000 / 120 000 ₽</td></tr><tr><td>Обязательные платежи</td><td>30 000 / 35 000 / 45 000 ₽</td></tr><tr><td>Цели</td><td>5 000 / 15 000 / 25 000 ₽</td></tr><tr class="total"><td>Деньги на жизнь</td><td>25 000 / 30 000 / 50 000 ₽</td></tr><tr class="total"><td>Бюджет на день (30 дней)</td><td>833 / 1 000 / 1 667 ₽</td></tr></table>', 'При доходе 60 000 ₽ и аренде основная задача удержать обязательные платежи до половины дохода и начать с маленькой цели, хотя бы 5 000 ₽ на подушку.', 'При 120 000 ₽ денег на жизнь больше, но и соблазнов тоже. Здесь важнее всего откладывать на цели в день получки, иначе разница с 80 000 ₽ растворяется в доставке и такси.']), ('Шаги: как составить бюджет на месяц за 20 минут', ['Выпишите даты и суммы аванса и зарплаты на ближайший месяц.', 'Откройте выписку за прошлый месяц и выпишите все регулярные платежи, включая подписки.', 'Решите, сколько откладывать на цели. Начните с 5–10% дохода на подушку безопасности.', 'Посчитайте деньги на жизнь и бюджет на день в калькуляторе выше.', 'Каждый вечер сверяйтесь: потратили больше бюджета на день, значит завтрашний бюджет меньше.', 'В день следующей получки подведите итог и пересоберите план.']), ('Категории расходов: сколько их нужно', ['Для личного бюджета хватает 6–9 категорий: продукты, кафе и доставка, транспорт, дом, здоровье, одежда, развлечения, подарки, другое. Дробить сильнее имеет смысл, только если категория занимает больше 20% трат.', 'Категории нужны, чтобы раз в период найти один крупный рычаг экономии. Каждый день смотреть нужно не на категории, а на бюджет на день.']), ('Частые ошибки в бюджете на месяц', ['Считать весь доход деньгами на жизнь. Тогда обязательные платежи и цели «съедают» конец месяца.', 'Откладывать то, что осталось. Обычно не остается ничего. Цели переводятся в день получки.', 'Забывать годовые платежи: страховку, налоги, техосмотр. Их делят на 12 и добавляют в обязательные.', 'Резать еду вместо крупных трат. Сократить доставку на треть проще и полезнее, чем считать каждую покупку в магазине.', 'Бросать бюджет после первого перерасхода. Перерасход не ломает план, он только уменьшает бюджет на оставшиеся дни.']), ('Бюджет на месяц для семьи', ['Формула та же: общие доходы минус общие обязательные платежи минус общие цели. Сначала договоритесь, какие расходы общие, а какие личные, и у каждого будет свой бюджет на день.', 'Кубыш рассчитан на личный бюджет одного человека. Для семейного бюджета подойдет общая таблица: скачайте шаблон таблицы доходов и расходов и ведите один лист на семью.']), ('Таблица или приложение', ['Начать можно с таблицы: шаблон доходов и расходов с готовыми формулами есть на соседней странице. Минус таблицы в ручном вводе трат с телефона, из-за него бюджет обычно бросают через месяц.', 'Кубыш строит тот же план автоматически: доходы по датам получки, обязательные платежи, цели и бюджет на день. Траты вносятся скриншотом из банка, план пересчитывается сам.'])], 'faq': [('Как составить бюджет на месяц?', 'Выпишите доходы до следующей зарплаты, вычтите обязательные платежи и взносы на цели. Остаток разделите на число дней до получки, это бюджет на день.'), ('Как посчитать бюджет на день?', 'Деньги на жизнь (доход минус обязательные платежи минус цели) разделите на число дней до следующей зарплаты. Калькулятор на этой странице делает это сам.'), ('Сколько откладывать каждый месяц?', 'Начните с 5–10% дохода на подушку безопасности. Когда подушка достигнет 3–6 месяцев обязательных расходов, добавляйте другие цели.'), ('Что делать, если денег не хватает до зарплаты?', 'Проверьте период: считайте от получки до получки. Затем посмотрите долю обязательных платежей: если она больше 60% дохода, искать нужно там, а не в мелких тратах.'), ('Как планировать бюджет, если зарплата приходит 2 раза в месяц?', 'Делите месяц на два периода: от аванса до зарплаты и от зарплаты до аванса. Обязательные платежи распределите по датам, в которые они списываются.'), ('Какое приложение для бюджета на месяц выбрать?', 'Ищите приложение, которое считает от зарплаты, показывает бюджет на день и учитывает цели. Кубыш делает это на iPhone и сам подтягивает траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка.')], 'related': ['tablica-dohodov-i-rashodov', 'kak-raspredelit-zarplatu', 'pravilo-50-30-20']}
PAGES['pravilo-50-30-20'] = {'published': '2026-10-05', 'modified': '2026-10-05', 'title': 'Правило 50/30/20: как распределять зарплату, калькулятор и метод конвертов', 'desc': 'Правило 50/30/20: 50% на нужды, 30% на желания, 20% на накопления. Калькулятор, пример на 80 000 ₽, когда правило не работает и как его заменить методом конвертов.', 'h1': 'Правило 50/30/20: как распределить зарплату и когда оно не работает', 'lead': 'Правило 50/30/20 делит доход на три части: нужды, желания и накопления. Это хорошая отправная точка, но в России с арендой и кредитами пропорции часто не сходятся. Разбираем, как применять правило и чем его дополнить.', 'answer': '50% дохода идут на обязательное (жилье, кредиты, еда, транспорт), 30% на желания (кафе, развлечения, покупки), 20% на накопления и досрочное погашение долгов. Если обязательное занимает больше половины, уменьшайте желания, а не накопления.', 'tool': 'rule', 'app': {'title': 'Кубыш: цели с датами', 'img': 'goals-1-7.webp', 'alt': 'Цели в Кубыше: сумма в месяц и дата для каждой', 'points': ['Несколько целей на одном счете по приоритету', 'Сумма в месяц и дата для каждой цели', 'С каждой получки предлагает, сколько отложить', 'Подбирает вклады и накопительные счета под сроки целей']}, 'sections': [('Что такое правило 50/30/20', ['Правило придумали для простого старта: не нужно вести десятки категорий, достаточно трех корзин. Его популяризировали американские авторы книг о личных финансах, и с тех пор оно стало самым известным способом распределить зарплату.', 'Нужды (50%): то, без чего не обойтись. Аренда или ипотека, коммунальные услуги, связь, кредиты, базовые продукты, проезд.', 'Желания (30%): то, что делает жизнь приятнее, но без чего можно обойтись. Кафе и доставка, такси, одежда сверх необходимого, развлечения, подписки.', 'Накопления (20%): подушка безопасности, цели, досрочное погашение дорогих долгов.']), ('Пример на зарплату 80 000 ₽', ['<table class="data"><tr><th>Строка</th><th>Сумма</th></tr><tr><td>Нужды, 50%</td><td>40 000 ₽</td></tr><tr><td>Желания, 30%</td><td>24 000 ₽</td></tr><tr><td>Накопления, 20%</td><td>16 000 ₽</td></tr></table>', 'Если аренда 25 000 ₽, кредит 6 000 ₽ и связь с проездом 4 000 ₽, нужды без еды уже 35 000 ₽. На продукты остается 5 000 ₽ в месяц, этого мало. Значит, пропорции нужно сдвинуть: например, 60/25/15.']), ('Когда правило 50/30/20 не работает', ['Аренда в большом городе. Жилье само по себе может занимать 30–40% дохода, и половины на все нужды не хватает.', 'Кредиты. Пока платежи по долгам большие, правильнее направить часть «желаний» на досрочное погашение, чем держать 30% на развлечения.', 'Зарплата 2 раза в месяц. Проценты считаются от месяца, а деньги приходят частями. Без разбивки по получкам в конце периода оказывается, что желания уже потрачены, а нужды еще впереди.', 'Правило не говорит, сколько оптимально потратить сегодня. Оно делит месяц, но не день.']), ('Метод конвертов', ['Метод конвертов решает последнюю проблему. Деньги в день получки раскладываются по «конвертам»: аренда, продукты, транспорт, цели, развлечения. Тратить можно только из своего конверта. Когда конверт пуст, категория закрыта до следующей получки.', 'Раньше конверты были бумажными, сейчас их заменяют отдельные счета или приложения. Главное в методе не конверты, а решение заранее: сколько денег на что пойдет, пока они еще не потрачены.', 'В Кубыше накопления лежат на одном счете, а внутри распределены по целям, как по конвертам. Видно, сколько отложено на каждую цель и когда она будет достигнута.']), ('Шаги: как применить 50/30/20 к своей зарплате', ['Посчитайте доход за месяц после налога, включая аванс.', 'Выпишите все нужды и посмотрите, какую долю дохода они занимают.', 'Если нужды больше 50%, сдвиньте пропорции, но оставьте на накопления хотя бы 10%.', 'Накопления переводите в день получки, отдельно от карты для трат.', 'Желания разделите на дни до следующей зарплаты, получится бюджет на день.', 'Через 2 периода посмотрите, какие пропорции реально работают, и закрепите их.']), ('50/30/20 или бюджет на день', ['Правило хорошо для первого плана. Но в течение месяца решения принимаются каждый день: можно ли зайти в кафе, купить кроссовки, заказать такси. Для этого нужна одна цифра на сегодня, а не три процента на месяц.', 'Кубыш объединяет оба подхода. Он берет ваш доход по датам получки, вычитает нужды и цели и показывает, сколько оптимально потратить сегодня. Пропорции при этом вы задаете сами.'])], 'faq': [('Что такое правило 50 30 20?', 'Способ распределить доход: 50% на обязательные расходы, 30% на желания, 20% на накопления. Подходит как отправная точка для первого бюджета.'), ('От какой суммы считать 50/30/20?', 'От дохода после налога, то есть от суммы, которая приходит на карту за месяц, включая аванс.'), ('Что делать, если на нужды уходит больше 50%?', 'Сдвиньте пропорции, например к 60/25/15. Уменьшайте желания, а накопления держите хотя бы на 10%.'), ('Куда относить кредиты?', 'Минимальный платеж относится к нуждам. Досрочное погашение дорогих кредитов можно считать частью 20% накоплений.'), ('Чем метод конвертов отличается от 50/30/20?', 'Правило задает пропорции, а конверты задают лимит на каждую категорию. Конверты удобнее для ежедневных решений, правило для общей картины.'), ('Есть ли приложение для 50/30/20?', 'Подойдет любое приложение, где можно задать доли и цели. Кубыш на iPhone считает от зарплаты, держит цели и показывает бюджет на день.')], 'related': ['kak-raspredelit-zarplatu', 'byudzhet-na-mesyats', 'kak-kopit-dengi']}
PAGES['kak-kopit-dengi'] = {'published': '2026-09-15', 'modified': '2026-10-05', 'title': 'Как накопить деньги с зарплаты: пошаговый план, калькулятор и примеры целей', 'desc': 'Как начать копить и накопить деньги с обычной зарплаты: сколько откладывать, куда класть, как копить на несколько целей. Калькулятор и примеры: отпуск, телефон, свадьба.', 'h1': 'Как накопить деньги с зарплаты: план, который не ломается', 'lead': 'Накопить получается не у тех, кто больше зарабатывает, а у тех, кто откладывает первым и видит дату цели. Ниже пошаговый план, калькулятор взноса и примеры на типичные цели.', 'answer': 'Откладывайте в день получки, а не в конце месяца. Начните с 5–10% дохода на подушку безопасности, потом добавляйте цели по приоритету. Для каждой цели посчитайте сумму в месяц: стоимость минус уже накопленное, деленные на число месяцев.', 'tool': 'savings', 'app': {'title': 'Кубыш: цели с датами', 'img': 'goals-1-7.webp', 'alt': 'Цели в Кубыше: сумма в месяц и дата для каждой', 'points': ['Несколько целей на одном счете по приоритету', 'Сумма в месяц и дата для каждой цели', 'С каждой получки предлагает, сколько отложить', 'Подбирает вклады и накопительные счета под сроки целей']}, 'sections': [('Почему не получается копить', ['Главная причина: откладывать то, что осталось. В конце месяца обычно не остается ничего, и не потому, что денег мало, а потому что свободные деньги всегда находят применение.', 'Вторая причина: цель без даты. «Накопить на отпуск» не мотивирует. «Откладывать 6 000 ₽ в месяц, чтобы в июле было 90 000 ₽» мотивирует, потому что видно, как каждая трата сдвигает дату.', 'Третья причина: несколько целей сразу. Подушка, отпуск и телефон спорят за одни деньги, и в итоге не копится ни на что. Нужен порядок.']), ('Шаги: как начать копить деньги', ['Посчитайте обязательные платежи и деньги на жизнь, чтобы понять, сколько реально можно откладывать.', 'Начните с подушки безопасности: хотя бы 5–10% дохода, пока не наберется 3–6 месяцев обязательных расходов.', 'Откладывайте в день получки автоматическим переводом на отдельный счет.', 'Для каждой цели запишите сумму и дату, посчитайте взнос в калькуляторе выше.', 'Расставьте цели по приоритету: сначала подушка, потом ближайшая важная покупка.', 'Раз в период проверяйте, успеваете ли, и сдвигайте даты честно, а не бросайте план.']), ('Сколько откладывать с зарплаты', ['<table class="data"><tr><th>Доход и доля</th><th>Результат</th></tr><tr><td>Зарплата 60 000 ₽, 10%</td><td>6 000 ₽ в месяц, 72 000 ₽ за год</td></tr><tr><td>Зарплата 80 000 ₽, 15%</td><td>12 000 ₽ в месяц, 144 000 ₽ за год</td></tr><tr><td>Зарплата 120 000 ₽, 20%</td><td>24 000 ₽ в месяц, 288 000 ₽ за год</td></tr></table>', 'Точная доля зависит от обязательных платежей. Если аренда и кредиты занимают больше половины дохода, начните с 5% и увеличивайте после каждого повышения зарплаты: откладывайте половину прибавки.']), ('Примеры целей', ['Отпуск. Посчитайте билеты, жилье и траты на месте, добавьте 10% запаса. Отпуск за 90 000 ₽ через 10 месяцев требует 9 000 ₽ в месяц. Если начать за год, хватит 7 500 ₽.', 'Телефон. Новый телефон за 100 000 ₽ за 8 месяцев: 12 500 ₽ в месяц. Это часто выгоднее рассрочки: нет переплаты и не появляется новый обязательный платеж.', 'Свадьба. Крупная цель с жесткой датой. Посчитайте бюджет по статьям, вычтите то, что уже есть, и разделите на месяцы до даты. Если взнос не помещается в бюджет, сокращайте смету сейчас, а не за месяц до события.', 'Квартира и машина. Для таких целей отдельные разборы: как накопить на первоначальный взнос и как накопить на машину.']), ('Как копить на несколько целей сразу', ['Цели не должны делить деньги поровну. Сначала финансируется самая важная, потом следующая. Подушка почти всегда первая: без нее любая непредвиденная трата забирает деньги у остальных целей.', 'Пример: на цели 15 000 ₽ в месяц. Подушка на 180 000 ₽ получает 9 000 ₽ и наберется за 20 месяцев. Отпуск на 90 000 ₽ получает 6 000 ₽ и будет готов через 15 месяцев.', 'Кубыш распределяет накопления по целям именно так: один счет, внутри цели по приоритету, для каждой видна дата. Перед крупной покупкой видно, на сколько она сдвинет цели.']), ('Куда класть накопления', ['Деньги на цели держите отдельно от карты для трат: на накопительном счете или вкладе. Срок вклада выбирайте по сроку цели, чтобы не потерять проценты при досрочном снятии.', 'Подушку держите там, откуда деньги можно забрать за день: накопительный счет подходит лучше вклада.', 'Кубыш подбирает вклады и накопительные счета под сроки ваших целей и показывает доход в месяц. Счета он не открывает и деньги не переводит.']), ('Как накопить быстрее', ['Откладывайте половину каждой прибавки к зарплате и все премии, пока не дойдете до цели.', 'Найдите одну крупную категорию трат, например доставку или такси, и сократите ее на треть. Это дает больше, чем отказ от десятка мелочей.', 'Не берите новые кредиты и рассрочки, пока копите: они превращают будущие накопления в обязательные платежи.'])], 'faq': [('Как начать копить деньги с маленькой зарплаты?', 'Начните с небольшой суммы, но откладывайте ее в день получки. Даже 3 000 ₽ в месяц дают 36 000 ₽ за год и привычку.'), ('Сколько процентов зарплаты откладывать?', 'Ориентир 10–20%. Если обязательные платежи большие, начните с 5% и откладывайте половину каждой прибавки.'), ('Как быстро накопить деньги?', 'Сократите одну крупную категорию трат, направляйте на цель премии и прибавки, не берите новые кредиты. И держите дату цели перед глазами.'), ('На что копить в первую очередь?', 'На подушку безопасности в размере 3–6 месяцев обязательных расходов. Без нее любая неожиданность съедает остальные накопления.'), ('Где хранить накопления?', 'Отдельно от карты для трат: накопительный счет для подушки, вклад со сроком цели для крупных покупок.'), ('Какое приложение помогает копить?', 'Ищите приложение с целями, датами и расчетом взноса от зарплаты. Кубыш на iPhone держит несколько целей на одном счете и подбирает вклады под их сроки.')], 'related': ['prilozhenie-kopilka', 'finansovaya-podushka', 'kak-nakopit-na-kvartiru']}
PAGES['finansovaya-podushka'] = {'published': '2026-09-15', 'modified': '2026-10-05', 'title': 'Финансовая подушка безопасности: сколько нужно, как накопить и где хранить', 'desc': 'Финансовая подушка безопасности: размер в 3–6 месяцев обязательных расходов, калькулятор, как накопить с зарплаты и где хранить: накопительный счет или вклад.', 'h1': 'Финансовая подушка безопасности: размер, как накопить и где хранить', 'lead': 'Финансовая подушка это запас денег на случай потери дохода или крупной непредвиденной траты. Разбираем, какой размер нужен именно вам, как собрать подушку с обычной зарплаты и где ее держать.', 'answer': 'Подушка безопасности равна 3–6 месяцам обязательных расходов, а не дохода. Если обязательные платежи 40 000 ₽ в месяц, ориентир 120 000–240 000 ₽. Копите ее первой, с каждой зарплаты, и держите на накопительном счете, откуда деньги можно забрать за день.', 'tool': 'cushion', 'app': {'title': 'Кубыш: цели с датами', 'img': 'goals-1-7.webp', 'alt': 'Цели в Кубыше: сумма в месяц и дата для каждой', 'points': ['Несколько целей на одном счете по приоритету', 'Сумма в месяц и дата для каждой цели', 'С каждой получки предлагает, сколько отложить', 'Подбирает вклады и накопительные счета под сроки целей']}, 'sections': [('Зачем нужна финансовая подушка', ['Подушка защищает от трех ситуаций: потеря работы, болезнь и крупная внезапная трата, например ремонт машины или зубов. Без запаса такие события превращаются в кредит под высокий процент.', 'Есть и второй эффект, менее заметный: спокойствие. Человек с подушкой принимает решения о работе и деньгах без паники, потому что знает, что несколько месяцев продержится.']), ('Какой размер подушки нужен', ['Считайте от обязательных расходов, а не от дохода: аренда или ипотека, кредиты, коммунальные услуги, связь, еда, проезд. Развлечения в подушку не входят.', '<table class="data"><tr><th>Расходы в месяц</th><th>Подушка 3–6 мес.</th></tr><tr><td>Обязательные расходы 30 000 ₽</td><td>90 000–180 000 ₽</td></tr><tr><td>Обязательные расходы 45 000 ₽</td><td>135 000–270 000 ₽</td></tr><tr><td>Обязательные расходы 60 000 ₽</td><td>180 000–360 000 ₽</td></tr></table>', '3 месяца достаточно, если работа стабильная и в семье два дохода. 6 месяцев нужно, если доход один, есть кредиты или иждивенцы, а работу в вашей сфере ищут долго.']), ('Шаги: как накопить финансовую подушку', ['Посчитайте обязательные расходы за месяц и умножьте на 3. Это первая цель.', 'Откройте отдельный накопительный счет только для подушки.', 'В день каждой получки переводите туда фиксированную сумму, хотя бы 5–10% дохода.', 'Направляйте на подушку премии, налоговые вычеты и часть прибавок.', 'Дойдя до 3 месяцев, решите, наращивать ли до 6 или переходить к другим целям.', 'Если пришлось взять из подушки, восстановите ее в первую очередь.']), ('Сколько времени займет', ['При обязательных расходах 40 000 ₽ подушка на 3 месяца это 120 000 ₽. Откладывая 8 000 ₽ в месяц, вы соберете ее за 15 месяцев. Если добавить премию 30 000 ₽ раз в год, срок сократится примерно до 12 месяцев.', 'Подушку не нужно собирать до копейки, прежде чем копить на что-то еще. Можно параллельно откладывать на близкую цель, но подушка получает приоритет.']), ('Где хранить подушку безопасности', ['Главные требования: деньги доступны за 1 день, не теряют проценты при снятии и защищены. Накопительный счет в крупном банке подходит лучше всего: проценты начисляются, а снять можно в любой момент.', 'Вклад подходит для части подушки, которую точно не понадобится трогать в ближайшие месяцы. Досрочное закрытие обычно лишает процентов.', 'Не держите подушку в акциях, валюте с риском блокировки или на карте для трат: в первом случае она может просесть в нужный момент, во втором незаметно растратиться.', 'Вклады и счета в банках России застрахованы Агентством по страхованию вкладов в пределах установленного лимита на один банк.']), ('Подушка и другие цели', ['Когда подушка собрана, деньги, которые шли в нее, освобождаются для других целей: отпуска, первоначального взноса, машины. Важно не тратить их на жизнь, а сразу назначить новую цель.', 'Кубыш держит подушку первой целью и показывает, когда она будет собрана. Остальные цели идут следом по приоритету, а под их сроки Кубыш подбирает вклады и накопительные счета.'])], 'faq': [('Сколько должна быть финансовая подушка?', '3–6 месяцев обязательных расходов. При расходах 40 000 ₽ в месяц это 120 000–240 000 ₽.'), ('Как посчитать размер подушки безопасности?', 'Сложите обязательные расходы за месяц и умножьте на 3–6. Калькулятор на этой странице делает это сам.'), ('Где лучше хранить финансовую подушку?', 'На накопительном счете: деньги доступны в любой момент и приносят проценты. Часть, которая точно не понадобится, можно положить на вклад.'), ('Как быстро накопить подушку безопасности?', 'Откладывайте в день получки фиксированную сумму и направляйте на подушку все премии и вычеты. Не начинайте новые крупные цели, пока не соберете 3 месяца.'), ('Можно ли тратить подушку?', 'Да, для этого она и нужна: потеря дохода, лечение, срочный ремонт. Но после траты восстановите ее в первую очередь.'), ('Нужна ли подушка, если есть кредитная карта?', 'Да. Кредитка дает доступ к деньгам, но под высокий процент и с обязательством вернуть. Подушка это ваши деньги без переплаты.')], 'related': ['kak-kopit-dengi', 'prilozhenie-kopilka', 'byudzhet-na-mesyats']}
PAGES['kuda-uhodyat-dengi'] = {'published': '2026-10-05', 'modified': '2026-10-05', 'title': 'Куда уходят деньги: как узнать и что с этим делать без жесткой экономии', 'desc': 'Куда уходят деньги и как это узнать: анализ трат за период, главные утечки, один крупный рычаг вместо десятка запретов. Пример, шаги и как экономить без стресса.', 'h1': 'Куда уходят деньги и как это узнать за один вечер', 'lead': 'Ощущение «зарплата пришла, а денег нет» почти всегда означает не большие траты, а невидимые. Разбираем, как за один вечер понять, куда уходят деньги, и что менять, чтобы не жить на сплошных запретах.', 'answer': 'Выгрузите траты за 1–2 последних периода, разложите их по 6–9 категориям и найдите 1–2 категории, которые выросли или занимают больше 15–20%. Обычно это доставка, такси, подписки и мелкие покупки «по пути». Сокращайте одну крупную утечку, а не все сразу.', 'app': {'title': 'Кубыш показывает, куда уходят деньги', 'img': 'screenshot-1-7.webp', 'alt': 'Траты скриншотом в Кубыше', 'points': ['Траты одним скриншотом из любого банка, категории расставляются сами', 'Темп трат: дефицит или профицит к концу периода', 'Перед покупкой видно, хватит ли денег и откуда их взять', 'Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка']}, 'sections': [('Почему кажется, что деньги исчезают', ['Крупные траты мы помним: аренду, отпуск, технику. Исчезают мелкие и регулярные: кофе, доставка, такси, подписки, перекусы. По отдельности они незаметны, а за месяц складываются в десятки тысяч.', 'Вторая причина: деньги приходят частями. Аванс кажется отдельным «бонусом», и его тратят свободнее, хотя он часть той же месячной суммы.', 'Третья причина: отсутствие лимита. Пока нет цифры «сегодня оптимально потратить столько», любая трата кажется допустимой.']), ('Шаги: как узнать, куда уходят деньги', ['Выгрузите выписку из банка за последний месяц или период от получки до получки.', 'Разложите траты по 6–9 категориям: продукты, кафе и доставка, транспорт, дом, здоровье, одежда, развлечения, подписки, другое.', 'Посчитайте долю каждой категории от всех трат.', 'Отметьте категории, которые больше 15–20% или выросли по сравнению с прошлым месяцем.', 'Отдельно выпишите все подписки и регулярные списания, многие из них давно не нужны.', 'Выберите одну категорию, которую сократите на треть в следующем периоде.']), ('Пример: куда ушли 80 000 ₽', ['<table class="data"><tr><th>Строка</th><th>Сумма</th></tr><tr><td>Обязательные платежи</td><td>35 000 ₽</td></tr><tr><td>Продукты</td><td>14 000 ₽</td></tr><tr><td>Кафе и доставка</td><td>11 000 ₽</td></tr><tr><td>Такси</td><td>6 500 ₽</td></tr><tr><td>Подписки</td><td>2 800 ₽</td></tr><tr><td>Покупки и развлечения</td><td>10 700 ₽</td></tr><tr class="total"><td>Отложено на цели</td><td>0 ₽</td></tr></table>', 'Здесь главная утечка не одна покупка, а доставка вместе с такси: 17 500 ₽ в месяц. Если сократить их на треть, освобождается почти 6 000 ₽, которых хватает, чтобы начать подушку безопасности.', 'Подписки на 2 800 ₽ проверяются за 10 минут: обычно половина из них не используется.']), ('Как экономить деньги без жесткой экономии', ['Не режьте все сразу. План из десяти запретов ломается на третий день. Одна крупная категория, сокращенная на треть, дает больше и держится дольше.', 'Сначала откладывайте, потом тратьте. Сумма на цели переводится в день получки, и экономия перестает быть подвигом: тратите то, что осталось.', 'Дайте себе бюджет на день. Когда видно, что сегодня оптимально потратить 1 000 ₽, решение «зайти в кафе» принимается спокойно, без чувства вины и без пересчета в голове.', 'Сэкономленное в конкретный день не обязательно отправлять в цели. Порадуйте себя: это помогает не бросить план.']), ('Книга «Куда уходят деньги»', ['Многие ищут этот запрос из-за книги Петра Борисова о личных финансах. Ее главная мысль совпадает с этим разбором: деньги уходят не на большое, а на незаметное, и первым шагом всегда идет учет.', 'Учет при этом не обязан быть ручным. Достаточно видеть траты по категориям раз в период и бюджет на день каждый день.']), ('Учет вручную или в приложении', ['Таблица работает, если вносить каждую трату. У большинства это заканчивается через 2–3 недели. Шаблон таблицы доходов и расходов с формулами есть на соседней странице.', 'Кубыш берет ввод на себя: траты вносятся скриншотом из банка, категории расставляются сами, а темп показывает, идете ли вы в плюс или в минус к концу периода.'])], 'faq': [('Как узнать, куда уходят деньги?', 'Выгрузите траты за период, разложите по категориям и найдите 1–2 категории больше 15–20% от всех трат. Обычно это доставка, такси и подписки.'), ('Почему деньги быстро заканчиваются?', 'Из-за мелких регулярных трат и отсутствия лимита на день. Плюс многие тратят аванс как отдельные деньги, хотя это часть месячного дохода.'), ('Как перестать тратить лишнее?', 'Откладывайте на цели в день получки и задайте себе бюджет на день. Сокращайте одну крупную категорию, а не все подряд.'), ('Сколько категорий трат вести?', '6–9 достаточно. Больше имеет смысл, только если категория занимает больше 20% трат.'), ('Как экономить и не чувствовать себя ограниченным?', 'Не запрещайте все сразу, выберите одну утечку. И разрешайте себе тратить в пределах бюджета на день без чувства вины.'), ('Есть ли приложение, которое само показывает, куда уходят деньги?', 'Кубыш на iPhone раскладывает траты по категориям по скриншоту из банка и показывает темп трат до конца периода. Сбер, Т-Банк, Яндекс Банк, Альфа-Банк и Озон Банк можно подключить, тогда траты подтянутся сами.')], 'related': ['tablica-dohodov-i-rashodov', 'byudzhet-na-mesyats', 'prilozhenie-dlya-kontrolya-rashodov']}
PAGES['kak-raspredelit-zarplatu'] = {'published': '2026-09-15', 'modified': '2026-10-05', 'title': 'Как распределить зарплату и аванс: план, чтобы хватило до следующей получки', 'desc': 'Как распределить зарплату и аванс на месяц, чтобы денег хватило до получки: порядок, калькулятор бюджета на день, пример на 80 000 ₽ и что делать, если не хватает.', 'h1': 'Как распределить зарплату и аванс, чтобы хватило до следующей получки', 'lead': 'Деньги заканчиваются до зарплаты не потому, что их мало, а потому что их распределяют в неправильном порядке. Ниже порядок, который работает с авансом и зарплатой, калькулятор и разбор, что делать, если денег все равно не хватает.', 'answer': 'Распределяйте в день получки и в таком порядке: обязательные платежи до следующей получки, взнос на цели, остаток на жизнь. Остаток разделите на дни до следующего поступления. Аванс и зарплату считайте отдельными периодами.', 'tool': 'budget', 'app': {'title': 'Кубыш ведет этот план сам', 'img': 'plan-1-7.webp', 'alt': 'План периода в Кубыше: обязательное, жизнь и накопления', 'points': ['План от получки до получки за 2 минуты', 'Бюджет на день и запас в днях до зарплаты', 'Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами', 'Цели с суммой в месяц и датой']}, 'sections': [('Порядок распределения зарплаты', ['Обязательные платежи. Все, что спишется до следующей получки: аренда, кредиты, связь, подписки, проездной.', 'Цели. Подушка безопасности и другие цели. Перевод в день получки на отдельный счет.', 'Деньги на жизнь. Остаток. Его делят на дни до следующего поступления, получается бюджет на день.', 'Порядок важнее процентов. Если начать с трат, обязательные платежи и цели окажутся в конце месяца, когда денег уже нет.']), ('Как распределить аванс и зарплату', ['Аванс приходит в середине месяца, зарплата в конце или начале следующего. Обычно аванс меньше, а крупные платежи, например аренда, приходятся на зарплату.', 'Посмотрите даты обязательных платежей и привяжите каждый к ближайшей получке перед ним. Аренда 1-го числа оплачивается из зарплаты 25-го, кредит 15-го из аванса 10-го.', 'В каждом периоде считайте свой бюджет на день. Так не будет ситуации, когда аванс потрачен свободно, а с зарплаты нужно закрыть все платежи.']), ('Пример: аванс 32 000 ₽ и зарплата 48 000 ₽', ['<table class="data"><tr><th>Строка</th><th>Сумма</th></tr><tr class="total"><td>Период 10–25 (аванс)</td><td>32 000 ₽</td></tr><tr><td>Кредит, связь, подписки</td><td>8 500 ₽</td></tr><tr><td>На цели</td><td>6 000 ₽</td></tr><tr><td>Бюджет на день, 15 дней</td><td>1 167 ₽</td></tr><tr class="total"><td>Период 25–10 (зарплата)</td><td>48 000 ₽</td></tr><tr><td>Аренда, проездной</td><td>26 500 ₽</td></tr><tr><td>На цели</td><td>9 000 ₽</td></tr><tr><td>Бюджет на день, 15 дней</td><td>833 ₽</td></tr></table>', 'Бюджет на день в периодах разный, и это нормально: важно, что в каждом из них деньги совпадают с реальностью.']), ('Шаги: как распределить зарплату за 10 минут', ['Запишите даты и суммы аванса и зарплаты.', 'Привяжите каждый обязательный платеж к получке перед ним.', 'Решите, сколько откладывать на цели с каждой получки.', 'Посчитайте деньги на жизнь и бюджет на день в калькуляторе выше.', 'В день получки сразу оплатите обязательное и переведите на цели.', 'Тратьте в пределах бюджета на день, после крупной траты пересчитайте его.']), ('Что делать, если не хватает денег до зарплаты', ['Проверьте долю обязательных платежей. Если они больше 60% дохода, проблема в них: рефинансирование кредита, пересмотр аренды, отказ от лишних подписок.', 'Проверьте период. Если бюджет считается с 1-го числа, а зарплата 25-го, в конце календарного месяца всегда будет дефицит. Переходите на период от получки до получки.', 'Найдите одну крупную утечку: доставку, такси, покупки по пути. Сократите ее на треть, а не все траты сразу.', 'Не закрывайте дефицит кредитками и займами до зарплаты. Это переносит проблему на следующий месяц с переплатой.', 'Начните с маленькой подушки, хотя бы 10 000 ₽. Она избавит от займов в последнюю неделю.']), ('Правило 50/30/20 и бюджет на день', ['Правило 50/30/20 предлагает 50% на нужды, 30% на желания и 20% на накопления. Это хороший ориентир, но в нем нет дат получки и ответа на вопрос, сколько оптимально потратить сегодня.', 'Кубыш соединяет оба подхода: считает от ваших дат аванса и зарплаты, вычитает платежи и цели и показывает бюджет на день, запас в днях до получки и темп трат.'])], 'faq': [('Как правильно распределить зарплату?', 'В день получки: сначала обязательные платежи до следующей получки, затем взнос на цели, остаток делите на дни до следующего поступления.'), ('Как распределить аванс и зарплату?', 'Считайте их отдельными периодами. Каждый обязательный платеж привяжите к получке перед ним и в каждом периоде считайте свой бюджет на день.'), ('Как дожить до зарплаты?', 'Посчитайте деньги на жизнь до получки и разделите на оставшиеся дни. Тратьте в пределах этой суммы, крупные покупки переносите на следующий период.'), ('Почему не хватает денег до зарплаты?', 'Чаще всего из-за неправильного периода (бюджет с 1-го числа), высокой доли обязательных платежей или одной крупной незаметной категории трат.'), ('Сколько откладывать с зарплаты?', 'Ориентир 10–20%. Если денег не хватает до зарплаты, начните с 5% на маленькую подушку, она избавит от займов.'), ('Какое приложение помогает распределить зарплату?', 'Кубыш на iPhone строит план от получки до получки, учитывает аванс и зарплату и показывает бюджет на день.')], 'related': ['byudzhet-na-mesyats', 'pravilo-50-30-20', 'tablica-dohodov-i-rashodov']}

# --- Тонкие страницы доведены 06.10.2026 ---
PAGES['kak-nakopit-na-kvartiru'] = {'published': '2026-09-15', 'modified': '2026-10-06', 'title': 'Как накопить на квартиру или первоначальный взнос: расчет и план с зарплаты', 'desc': 'Как накопить на квартиру или первоначальный взнос по ипотеке с обычной зарплаты: сколько откладывать, сколько лет займет, куда класть деньги. Калькулятор и примеры.', 'h1': 'Как накопить на квартиру: первоначальный взнос, срок и план с зарплаты', 'lead': 'Накопить на квартиру целиком с обычной зарплаты в России сложно, а на первоначальный взнос реально за 3–5 лет. Разбираем, как посчитать цель, сколько откладывать и как не потерять деньги, пока копите.', 'answer': 'Начните с цели «первоначальный взнос», а не «вся квартира». Взнос обычно 20–30% стоимости. Разделите его на число месяцев до покупки, это ежемесячный взнос. Если он не помещается в бюджет, сдвигайте срок или выбирайте квартиру дешевле, а не отказывайтесь от подушки безопасности.', 'tool': 'savings', 'app': {'title': 'Накопления приносят доход', 'img': 'deposits-1-7.webp', 'alt': 'Подбор вкладов в Кубыше под сроки целей', 'points': ['Цели с суммой в месяц и датой', 'Подбор вкладов и накопительных счетов под срок цели', 'Доход от вкладов в месяц', 'Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка']}, 'sections': [('Накопить на квартиру целиком или на взнос', ['Квартира за 7–9 млн ₽ при зарплате 80–120 тысяч требует 15–25 лет накоплений. За это время цены и ставки изменятся несколько раз, поэтому большинство копит на первоначальный взнос и берет ипотеку.', 'Копить на взнос выгоднее еще и потому, что с большим взносом ниже переплата: банк дает лучшие условия, а сумма кредита меньше. Каждые 10% взноса заметно снижают итоговую переплату.']), ('Пример расчета первоначального взноса', ['<table class="data"><tr><th>Строка</th><th>Сумма</th></tr><tr><td>Стоимость квартиры</td><td>8 000 000 ₽</td></tr><tr><td>Первоначальный взнос 20%</td><td>1 600 000 ₽</td></tr><tr><td>Расходы на сделку и ремонт, оценка</td><td>400 000 ₽</td></tr><tr class="total"><td>Цель</td><td>2 000 000 ₽</td></tr><tr><td>Уже накоплено</td><td>300 000 ₽</td></tr><tr class="total"><td>Осталось</td><td>1 700 000 ₽</td></tr><tr class="total"><td>Взнос в месяц на 4 года</td><td>35 417 ₽</td></tr></table>', 'Не забывайте про расходы сверх взноса: оценка, страховка, госпошлина, переезд и хотя бы минимальный ремонт. Без них взнос будет собран, а въехать будет не на что.', 'Проценты по вкладу или накопительному счету за 4 года могут дать заметную часть суммы, но в расчет их лучше не закладывать: ставки меняются. Пусть они будут запасом.']), ('Шаги: план накоплений на квартиру', ['Соберите подушку безопасности на 3–6 месяцев обязательных расходов. Без нее первая же неожиданность съест накопления на квартиру.', 'Посчитайте цель: взнос плюс расходы на сделку и ремонт.', 'Выберите срок и посчитайте взнос в месяц в калькуляторе выше.', 'Откладывайте в день получки на отдельный счет, не на карту для трат.', 'Направляйте на квартиру премии, налоговые вычеты и половину каждой прибавки.', 'Раз в полгода сверяйте цель с ценами на рынке и пересчитывайте взнос.']), ('Если взнос не помещается в бюджет', ['Сдвиньте срок. 35 000 ₽ в месяц за 4 года и 28 000 ₽ за 5 лет это одна и та же цель, но вторая не ломает бюджет.', 'Пересмотрите квартиру: другой район, площадь или вторичное жилье меняют цель на сотни тысяч.', 'Ищите крупный рычаг в тратах: доставка, такси, подписки. Сокращение одной категории на треть часто дает 5–10 тысяч в месяц.', 'Узнайте условия льготных ипотечных программ. Они меняются, поэтому проверяйте актуальные условия на сайтах банков и ДОМ.РФ, прежде чем строить на них план.', 'Не берите потребительский кредит на взнос: банк это видит, а новый платеж ухудшает условия ипотеки.']), ('Куда класть накопления на квартиру', ['Для срока 3–5 лет подходят вклады и накопительные счета в надежных банках. Делите сумму между несколькими банками, чтобы оставаться в пределах страхования вкладов.', 'Срок вклада выбирайте так, чтобы он заканчивался к моменту покупки или раньше. Досрочное закрытие обычно лишает процентов.', 'Кубыш подбирает вклады и накопительные счета под срок цели и показывает доход в месяц. Счета он не открывает, решение остается за вами.']), ('Квартира и другие цели', ['Пока копите на квартиру, жизнь продолжается: отпуск, техника, подарки. Если держать квартиру единственной целью, через год захочется все бросить.', 'Выделите на квартиру основную сумму, а небольшую часть оставьте на ближние цели. В Кубыше цели идут по приоритету, и видно, как отпуск сдвигает дату квартиры. Решение остается за вами, но оно осознанное.'])], 'faq': [('Сколько копить на первоначальный взнос?', 'Обычно взнос 20–30% стоимости квартиры. Для квартиры за 8 млн ₽ это 1,6–2,4 млн ₽ плюс расходы на сделку и ремонт.'), ('Сколько лет копить на квартиру?', 'На первоначальный взнос при откладывании 25–35 тыс. ₽ в месяц обычно 3–5 лет. На всю квартиру с обычной зарплатой 15–25 лет.'), ('Как быстро накопить на квартиру?', 'Откладывайте в день получки, направляйте на цель премии и прибавки, сократите одну крупную категорию трат. И не берите новых кредитов.'), ('Куда положить деньги, пока копишь на квартиру?', 'На вклады и накопительные счета со сроком до даты покупки, в нескольких банках в пределах страхования вкладов.'), ('Копить на квартиру или сразу брать ипотеку?', 'Зависит от ставок и вашей арендной платы. Но без подушки безопасности и минимального взноса ипотека рискованна: копите хотя бы до них.'), ('Какое приложение поможет накопить на квартиру?', 'Кубыш на iPhone держит цель с датой, считает взнос с каждой получки и подбирает вклады под срок цели.')], 'related': ['kak-kopit-dengi', 'finansovaya-podushka', 'kak-nakopit-na-mashinu']}
PAGES['kak-nakopit-na-mashinu'] = {'published': '2026-09-15', 'modified': '2026-10-06', 'title': 'Как накопить на машину: расчет, срок и сравнение с автокредитом', 'desc': 'Как накопить на машину с зарплаты: стоимость с учетом расходов на владение, сколько откладывать в месяц, сколько займет и когда выгоднее автокредит. Калькулятор и пример.', 'h1': 'Как накопить на машину и не остаться без денег после покупки', 'lead': 'Машина стоит дороже ценника: страховка, налог, обслуживание и топливо начинаются с первого дня. Разбираем, как посчитать настоящую цель, сколько откладывать и когда накопить выгоднее кредита.', 'answer': 'К цене машины прибавьте первый год владения: ОСАГО, налог, обслуживание, резину. Вычтите то, что уже есть, и разделите на число месяцев до покупки. Копить выгоднее автокредита, если вы готовы подождать 1,5–3 года: нет переплаты и нового обязательного платежа.', 'tool': 'savings', 'app': {'title': 'Кубыш: цели с датами', 'img': 'goals-1-7.webp', 'alt': 'Цели в Кубыше: сумма в месяц и дата для каждой', 'points': ['Сумма в месяц и дата для каждой цели', 'С каждой получки предлагает, сколько отложить', 'Подбирает вклады и накопительные счета под сроки целей', 'Видно, как крупная покупка сдвинет цели']}, 'sections': [('Сколько на самом деле стоит машина', ['Цена в объявлении это только часть суммы. В первый год добавляются ОСАГО и по желанию КАСКО, транспортный налог, техобслуживание, второй комплект резины, парковка и топливо.', '<table class="data"><tr><th>Строка</th><th>Сумма</th></tr><tr><td>Машина</td><td>1 800 000 ₽</td></tr><tr><td>ОСАГО и регистрация</td><td>15 000 ₽</td></tr><tr><td>Резина и обслуживание, первый год</td><td>60 000 ₽</td></tr><tr><td>Запас на непредвиденное</td><td>50 000 ₽</td></tr><tr class="total"><td>Цель</td><td>1 925 000 ₽</td></tr></table>', 'Топливо и парковку закладывайте не в цель, а в ежемесячный бюджет после покупки. Иначе машина будет куплена, а содержать ее окажется не из чего.']), ('Сколько откладывать на машину', ['<table class="data"><tr><th>Срок для цели 1 925 000 ₽</th><th>Взнос</th></tr><tr><td>За 2 года</td><td>80 208 ₽ в месяц</td></tr><tr><td>За 3 года</td><td>53 472 ₽ в месяц</td></tr><tr><td>За 4 года</td><td>40 104 ₽ в месяц</td></tr></table>', 'Если взнос не помещается в бюджет, есть три рычага: срок, модель и уже накопленное. Машина на 300 тысяч дешевле снижает взнос на 8–12 тысяч в месяц.']), ('Шаги: план накоплений на машину', ['Убедитесь, что есть подушка безопасности хотя бы на 3 месяца обязательных расходов.', 'Выберите модель и посчитайте цель с первым годом владения.', 'Посчитайте взнос в калькуляторе выше и сверьте с бюджетом.', 'Откладывайте в день получки на отдельный накопительный счет или вклад со сроком до покупки.', 'Посчитайте ежемесячные расходы на машину после покупки и проверьте, что они помещаются в бюджет.', 'За 2–3 месяца до покупки переведите деньги на счет, откуда их можно забрать без потери процентов.']), ('Накопить или взять автокредит', ['Автокредит дает машину сейчас, но с переплатой и новым обязательным платежом на годы. При высоких ставках переплата за 3–5 лет может составить сотни тысяч рублей.', 'Накопить дольше, зато без переплаты, а пока копите, деньги приносят проценты. Плюс вы проверяете, что бюджет выдерживает ежемесячный платеж такого размера.', 'Компромисс: накопить половину и взять кредит на остаток на короткий срок. Переплата меньше, а машина раньше. Решайте по цифрам: посчитайте переплату и сравните с ценой ожидания.']), ('Как накопить на машину быстрее', ['Направляйте на цель премии, налоговые вычеты и половину каждой прибавки.', 'Если продаете старую машину, учитывайте ее в плане как часть накопленного.', 'Сократите одну крупную категорию трат на время накоплений, например доставку или такси.', 'В Кубыше машина может быть одной из целей рядом с подушкой и отпуском. Видно дату каждой и как трата сдвигает покупку.'])], 'faq': [('Сколько откладывать на машину в месяц?', 'Цель с учетом первого года владения разделите на число месяцев. Для машины за 1,8 млн ₽ это около 53 тыс. ₽ в месяц на 3 года.'), ('Как быстро накопить на машину?', 'Откладывайте в день получки, направляйте на цель премии и прибавки, выберите модель дешевле или продайте старую машину.'), ('Что выгоднее: накопить или автокредит?', 'Накопить выгоднее по деньгам: нет переплаты. Кредит дает машину раньше. Посчитайте переплату и решите, стоит ли она того.'), ('Какие расходы учесть кроме цены машины?', 'ОСАГО, налог, обслуживание, резину, парковку и топливо. Первый год владения добавьте в цель, остальное в ежемесячный бюджет.'), ('Где хранить накопления на машину?', 'На накопительном счете или вкладе со сроком до даты покупки.'), ('Какое приложение поможет накопить на машину?', 'Кубыш на iPhone держит машину целью с датой, считает взнос с каждой получки и подбирает вклады под срок.')], 'related': ['kak-kopit-dengi', 'kak-nakopit-na-kvartiru', 'prilozhenie-kopilka']}
PAGES['prilozhenie-dlya-kontrolya-rashodov'] = {'published': '2026-09-15', 'modified': '2026-10-06', 'title': 'Приложение для учета расходов и доходов на iPhone: как выбрать в 2026 году', 'desc': 'Как выбрать приложение для учета расходов и доходов на iPhone: учетные трекеры, банковская аналитика и планировщики бюджета. Критерии выбора, сравнение подходов и вопросы перед установкой.', 'h1': 'Приложение для учета расходов: как выбрать то, которым будете пользоваться', 'lead': 'Большинство приложений для учета расходов бросают через 2–3 недели. Не потому, что они плохие, а потому что они отвечают не на тот вопрос. Разбираем типы приложений, критерии выбора и что спросить себя перед установкой.', 'answer': 'Выбирайте по главному вопросу. Если хотите знать, куда ушли деньги, хватит аналитики банка или учетного трекера. Если хотите знать, сколько оптимально потратить сегодня и хватит ли до зарплаты, нужен планировщик бюджета, который считает от получки до получки и учитывает цели.', 'app': {'title': 'Кубыш: план от получки до получки', 'img': 'insight-1-7.webp', 'alt': 'Инсайт дня в Кубыше: идешь с запасом, хватит ли до получки', 'points': ['Сколько оптимально потратить сегодня', 'На сколько дней хватит денег до зарплаты', 'Темп: идете в плюс или в минус к концу периода', 'Утром и вечером короткий план в уведомлении']}, 'sections': [('Три типа приложений для учета расходов', ['Аналитика в банковском приложении. Бесплатно и автоматически раскладывает траты по категориям. Минус: видит только один банк и показывает прошлое. Планов и целей обычно нет.', 'Учетные трекеры. Классический учет доходов и расходов с категориями, счетами и отчетами. Подходят тем, кто любит вести учет и анализировать. Минус: нужен регулярный ручной ввод или подключение банков, а ответ на вопрос «можно ли потратить сегодня» приходится считать самому.', 'Планировщики бюджета. Строят план на период и показывают, сколько оптимально потратить сегодня с учетом платежей и целей. Учет трат в них вторичен, главное ответ до покупки. Кубыш относится к этому типу.']), ('Сравнение подходов', ['<table class="data"><tr><th>Тип</th><th>На какой вопрос отвечает</th></tr><tr><td>Банковская аналитика</td><td>куда ушли деньги в одном банке</td></tr><tr><td>Учетный трекер</td><td>подробный учет и отчеты о прошлом</td></tr><tr><td>Планировщик бюджета</td><td>сколько оптимально потратить сегодня и хватит ли до зарплаты</td></tr></table>', 'Нет лучшего типа вообще, есть подходящий вам. Ошибка в том, чтобы ставить трекер, когда нужен план, и наоборот.']), ('Критерии выбора', ['Ввод трат. Сколько секунд занимает одна трата. Если больше 10, через месяц ввод прекратится. Удобные способы: автоматический импорт, скриншот из банка, голос или короткая фраза.', 'Период. Считает ли приложение от зарплаты до зарплаты или только по календарному месяцу. Для тех, кто получает аванс и зарплату, это решающий пункт.', 'Цели. Можно ли задать несколько целей с датами и видно ли, как покупка их сдвигает.', 'Ответ на сегодня. Показывает ли приложение одну понятную цифру: сколько оптимально потратить сегодня.', 'Безопасность. Нужен ли доступ к банку, логины и пароли. Чем меньше доступа, тем спокойнее.', 'Язык и платформа. Работает ли на iPhone, на русском и без VPN.']), ('Шаги: как выбрать приложение за вечер', ['Сформулируйте главный вопрос: куда уходят деньги или сколько можно тратить.', 'Отберите 2–3 приложения нужного типа.', 'Внесите в каждое траты за один день и засеките время.', 'Проверьте, есть ли бюджет на день и цели с датами.', 'Оставьте то, которым пользоваться легче всего, а не то, где больше функций.']), ('Почему приложения для учета бросают', ['Ручной ввод надоедает. Пропущенные дни копятся, и учет перестает совпадать с реальностью.', 'Отчеты о прошлом не помогают решить, можно ли купить что-то сегодня.', 'Красные графики и запреты вызывают чувство вины, и приложение хочется удалить.', 'Хорошее приложение снимает все три причины: быстрый ввод, ответ на сегодня и спокойный тон.']), ('Кубыш: планировщик вместо учета', ['Кубыш строит план от получки до получки: обязательные платежи, цели и бюджет на день. Траты вносятся скриншотом из любого банка, категории расставляются сами. Сбер, Т-Банк, Яндекс Банк, Альфа-Банк и Озон Банк можно подключить, тогда траты подтянутся сами.', 'Каждый день видно, сколько оптимально потратить, на сколько дней хватит денег и идете ли вы в плюс к концу периода. Работает на iPhone, первый период до получки бесплатный.'])], 'faq': [('Какое приложение для учета расходов выбрать?', 'Если нужно знать, куда ушли деньги, подойдет трекер или аналитика банка. Если нужно знать, сколько оптимально потратить сегодня, выбирайте планировщик бюджета, например Кубыш.'), ('Есть ли бесплатное приложение для учета расходов?', 'Аналитика в банковском приложении бесплатна. У Кубыша первый период до получки бесплатный, дальше подписка.'), ('Нужно ли подключать банк к приложению учета расходов?', 'Не обязательно. В Кубыше можно подключить Сбер, Т-Банк, Яндекс Банк, Альфа-Банк или Озон Банк, и траты подтянутся сами, записывать траты других банков из пушей и СМС или вносить их скриншотом. Деньги Кубыш не переводит.'), ('Какое приложение для учета расходов на айфон?', 'Кубыш сделан для iPhone: план от зарплаты до зарплаты, бюджет на день, цели и траты скриншотом.'), ('Чем учет расходов отличается от планирования бюджета?', 'Учет показывает прошлое, планирование показывает, что можно сделать сейчас, чтобы хватило до зарплаты и на цели.'), ('Чем заменить таблицу Excel?', 'Приложением с быстрым вводом трат и бюджетом на день. Если пока хотите таблицу, на сайте есть шаблон доходов и расходов с формулами.')], 'related': ['tablica-dohodov-i-rashodov', 'kuda-uhodyat-dengi', 'byudzhet-na-mesyats']}
PAGES['finansovyy-stress'] = {'published': '2026-09-15', 'modified': '2026-10-06', 'title': 'Тревога из-за денег: почему она появляется и как вернуть спокойствие', 'desc': 'Финансовая тревога и стресс из-за денег: почему переживания не проходят даже с ростом дохода и какие 5 шагов возвращают ощущение контроля без жесткой экономии.', 'h1': 'Тревога из-за денег: почему она не проходит с ростом зарплаты и что помогает', 'lead': 'Переживать из-за денег можно и с хорошей зарплатой. Тревогу вызывает не сумма на карте, а неизвестность: хватит ли до получки, можно ли купить, успеете ли к цели. Разбираем, откуда она берется и что реально помогает.', 'answer': 'Финансовую тревогу снижает не экономия, а ясность. Нужно знать три вещи: сколько оптимально потратить сегодня, хватит ли денег до следующей зарплаты и когда вы достигнете своих целей. Плюс небольшая подушка безопасности, которая убирает страх перед непредвиденным.', 'app': {'title': 'Кубыш: план от получки до получки', 'img': 'insight-1-7.webp', 'alt': 'Инсайт дня в Кубыше: идешь с запасом, хватит ли до получки', 'points': ['Сколько оптимально потратить сегодня', 'На сколько дней хватит денег до зарплаты', 'Темп: идете в плюс или в минус к концу периода', 'Утром и вечером короткий план в уведомлении']}, 'sections': [('Почему тревога не проходит с ростом дохода', ['С ростом зарплаты растут и траты, а неизвестность остается прежней. Человек с доходом 150 тысяч так же не знает, можно ли купить вещь за 10 тысяч, как и человек с доходом 50 тысяч.', 'Тревогу усиливают два плохих выхода из неизвестности. Первый: тратить с чувством вины и на всякий случай во всем себя ограничивать. Второй: перестать об этом думать и не копить вообще. Оба не работают.']), ('Признаки финансовой тревоги', ['Вы проверяете баланс по несколько раз в день, но все равно не понимаете, сколько оптимально потратить.', 'Каждая покупка сопровождается пересчетом в голове и сомнением.', 'В конце месяца непонятно, куда ушли деньги.', 'Цели откладываются, хотя деньги вроде бы есть.', 'Вы избегаете смотреть в банковское приложение.']), ('Шаги: как вернуть спокойствие', ['Посчитайте обязательные платежи до следующей зарплаты. Это деньги, которые уже не ваши, и от этого становится легче.', 'Определите деньги на жизнь и бюджет на день. Одна цифра на сегодня снимает большую часть пересчетов в голове.', 'Соберите маленькую подушку, хотя бы 10–20 тысяч. Она убирает страх перед любой неожиданной тратой.', 'Запишите цели с датами. Когда видно, что отпуск будет в июле, трата сегодня перестает казаться угрозой.', 'Разрешите себе тратить в пределах бюджета без чувства вины. Сэкономленное в конкретный день стоит потратить на себя.']), ('Почему запреты не помогают', ['Жесткая экономия держится несколько дней, а потом срывается в крупную трату, после которой тревога только сильнее.', 'Работает обратный подход: не запрещать, а разрешать в пределах плана. Когда видно, что сегодня оптимально потратить 1 500 ₽, кофе перестает быть предметом внутреннего спора.']), ('Когда стоит обратиться за помощью', ['Если долги растут, а платежи по кредитам занимают больше половины дохода, одного планирования мало. Стоит обратиться за бесплатной консультацией по финансовой грамотности, например на сайте Банка России, или к специалисту по долгам.', 'Если тревога мешает спать и работать, это повод поговорить с психологом. Финансовый план помогает, но не заменяет помощь, когда она нужна.']), ('Как помогает Кубыш', ['Кубыш создан ровно под эту задачу: меньше переживать из-за денег. Каждый день он показывает, сколько оптимально потратить сегодня, на сколько дней хватит денег и успеваете ли вы к целям.', 'Он не красит экран в красный за ресторан и не читает морали. Если вы идете с запасом, он так и говорит: запас можно спокойно потратить на себя.'])], 'faq': [('Почему я переживаю из-за денег, даже когда они есть?', 'Тревогу вызывает не сумма, а неизвестность: хватит ли до зарплаты и можно ли потратить сейчас. Ее снимает понятный план и бюджет на день.'), ('Как перестать переживать из-за денег?', 'Посчитайте обязательные платежи, бюджет на день и соберите небольшую подушку. Когда видно, что будет дальше, тревога снижается.'), ('Что такое финансовая тревога?', 'Постоянное беспокойство о деньгах, которое не зависит от размера дохода: пересчеты в голове, чувство вины за траты, избегание банковского приложения.'), ('Поможет ли экономия от тревоги?', 'Жесткая экономия обычно усиливает тревогу из-за срывов. Помогает план, в котором траты разрешены в пределах бюджета.'), ('Сколько нужно денег, чтобы не переживать?', 'Дело не в сумме. Но подушка безопасности на 3–6 месяцев обязательных расходов заметно снижает тревогу у большинства людей.'), ('Какое приложение помогает меньше переживать из-за денег?', 'Кубыш на iPhone показывает бюджет на день, запас до зарплаты и прогноз по целям, спокойным тоном и без запретов.')], 'related': ['skolko-mozhno-tratit', 'finansovaya-podushka', 'byudzhet-na-mesyats']}
# --- Новые и усиленные страницы (15.10.2026): отдельные интенты, без дублей с сильными страницами ---
PAGES["ne-hvataet-deneg-do-zarplaty"] = {
 "published":"2026-10-15", "modified":"2026-10-15",
 "title":"Не хватает денег до зарплаты: что делать сейчас и как выйти из круга",
 "desc":"Что делать, если не хватает денег до зарплаты: план на ближайшие дни, как дожить до получки без займов, почему деньги заканчиваются раньше и как выйти из круга за 2–3 зарплаты.",
 "h1":"Не хватает денег до зарплаты: что делать сейчас и как выйти из круга",
 "lead":"Если деньги заканчиваются за неделю до получки, дело почти никогда не в размере зарплаты. Дело в том, в каком порядке уходят деньги и видно ли заранее, что их не хватит. Ниже план на ближайшие дни, как дожить до зарплаты без займов и как за 2–3 получки выйти из этого круга.",
 "answer":"Посчитайте, сколько денег есть до следующей получки, вычтите платежи, которые нельзя пропустить, и разделите остаток на оставшиеся дни. Это ваш бюджет на день. Займ до зарплаты не берите: он переносит дефицит на следующий период с переплатой. Чтобы ситуация не повторилась, в следующую получку сначала оплатите обязательное и отложите небольшой резерв, а тратьте остаток.",
 "tool":"budget",
 "app":{"title":"Кубыш показывает, хватит ли до зарплаты","img":"insight-1-7.webp","alt":"Инсайт дня в Кубыше: идешь с запасом, темп периода и хватит ли до получки",
        "points":["Бюджет на сегодня и запас в днях до следующей получки","Темп периода: заранее видно, хватит ли денег до конца","После каждой траты бюджет на завтра пересчитывается сам","Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами"]},
 "sections":[
  ("Что сделать сегодня, если денег не хватает до зарплаты",[
   "Первое: посчитайте, а не гадайте. Тревога растет от неизвестности, а не от суммы. Откройте банковское приложение и выпишите три числа: сколько денег сейчас на всех картах и счетах, сколько дней до следующей получки и какие платежи обязательно спишутся до нее.",
   "Второе: отделите то, что нельзя пропустить. Аренда, платеж по кредиту, коммунальные услуги, связь, проезд до работы. Просрочка по этим платежам обходится дороже любой экономии: штрафы, пени, испорченная кредитная история.",
   "Третье: разделите остаток на дни. Деньги минус обязательное, деленные на дни до получки, это бюджет на день. Даже если он получился маленьким, это лучше, чем тратить вслепую и обнаружить ноль за три дня до зарплаты.",
   "Четвертое: проверьте, что можно перенести. Подписки, которые продлятся до получки, плановые покупки, встречи с тратами. Перенести не значит отказаться. Это значит сдвинуть на период, когда деньги будут."]),
  ("Пример: 9 дней до зарплаты и 14 000 ₽ на карте",[
   '<table class="data"><tr><th>Строка</th><th>Сумма</th></tr><tr><td>На картах сейчас</td><td>14 000 ₽</td></tr><tr><td>Коммунальные услуги</td><td>4 200 ₽</td></tr><tr><td>Проезд до работы</td><td>1 300 ₽</td></tr><tr><td>Связь и интернет</td><td>900 ₽</td></tr><tr class="total"><td>Обязательное до получки</td><td>6 400 ₽</td></tr><tr class="total"><td>Остается на жизнь</td><td>7 600 ₽</td></tr><tr class="total"><td>Бюджет на день, 9 дней</td><td>844 ₽</td></tr></table>',
   "844 ₽ в день на еду, бытовые мелочи и непредвиденное. Немного, но это честная цифра, с которой можно планировать. Например, купить продукты на неделю за 3 500 ₽ и оставить по 450 ₽ в день на остальное.",
   "Если бюджет на день получился меньше, чем нужно на еду, проблема не в тратах этой недели, а в плане всего периода. Как его пересобрать, разобрано ниже."]),
  ("Как дожить до зарплаты без займов",[
   "Продукты. Одна закупка на неделю по списку вместо ежедневных заходов в магазин. Ежедневные заходы почти всегда дороже: к хлебу добавляется то, что лежит у кассы.",
   "Доставка и такси. На эти дни переходите на самовывоз и общественный транспорт. Не навсегда, а до получки.",
   "Кешбэк и баллы. Проверьте бонусы в банке, магазинах и на маркетплейсах. Иногда там лежит несколько тысяч, которые пригодятся на продукты.",
   "Возврат и продажа. Вещи, которые можно вернуть в магазин или продать на сайте объявлений: ненужная техника, одежда с бирками, подарки, которые не пригодились.",
   "Долги вам. Если кто-то должен вам денег, сейчас хорошее время мягко напомнить.",
   "Разговор с банком. Если не получается внести платеж по кредиту, позвоните в банк до даты платежа. Банки охотнее идут навстречу, когда клиент обратился заранее, а не после просрочки."]),
  ("Почему не стоит брать займ до зарплаты",[
   "Займ до зарплаты выглядит как маленькая сумма на несколько дней. Но ставка по таким займам в пересчете на год измеряется сотнями процентов. Главная проблема даже не в переплате, а в том, что в день получки долг нужно вернуть, и на новый период денег снова не хватает. Так появляется круг: займ, получка, возврат, снова займ.",
   "Кредитная карта с льготным периодом безопаснее, но работает по той же логике. Если закрывать ее из следующей зарплаты, новый период начинается с дефицита. Пользуйтесь ей, только если точно знаете, из каких денег вернете долг.",
   "Если займы уже стали привычкой, на Госуслугах можно установить самозапрет на кредиты и займы. Он не решает проблему денег, но убирает самый дорогой выход из нее."]),
  ("Почему деньги заканчиваются раньше зарплаты",[
   "Бюджет считается по календарю, а не по получкам. Зарплата приходит 25-го, аванс 10-го, а траты мы мысленно считаем «за месяц». В первые дни после получки кажется, что денег много, а к концу периода внезапно мало.",
   "Обязательные платежи не отложены заранее. Аренда или кредит списываются в середине периода, и только тогда становится видно, сколько на самом деле было свободных денег.",
   "Мелкие траты не видны. Кофе, доставка, подписки, такси по 300–500 ₽ в моменте ничего не значат, а за две недели складываются в 10–15 тысяч.",
   "Нет резерва. Любая внеплановая трата, будь то сломанный телефон, лекарства или подарок, сразу пробивает бюджет, потому что ее нечем покрыть.",
   "Размер зарплаты влияет меньше, чем кажется. В нашем опросе людей с регулярным доходом самой частой проблемой оказалось «тратил больше, чем планировал», и она встречалась при любой зарплате."]),
  ("Шаги: как выйти из круга за 2–3 зарплаты",[
   "В день ближайшей получки сначала оплатите или отложите все обязательные платежи до следующей получки.",
   "Если есть долги до зарплаты, закройте первым самый дорогой, а не самый маленький.",
   "Отложите небольшой резерв, даже 3–5% дохода. Цель первых месяцев: 5–10 тысяч, которые закрывают последнюю неделю без займа.",
   "Остаток разделите на дни до следующей получки и сверяйтесь с этой цифрой каждый день.",
   "Аванс и зарплату считайте отдельными периодами: у каждого свои платежи и свой бюджет на день.",
   "В конце периода посмотрите, на что ушло больше всего, и выберите одну категорию, которую будете держать в рамках. Одну, а не все сразу."]),
  ("Как заранее понять, что денег не хватит",[
   "Самый полезный навык здесь: видеть дефицит не в последний день, а за 1–2 недели. Для этого достаточно сравнивать темп трат с планом. Если за первые 5 дней периода потрачено 40% денег на жизнь, к концу их не хватит, даже если сейчас на карте много.",
   "Вручную это считается так. Деньги на жизнь, деленные на дни периода, дают плановую сумму в день. Фактические траты с начала периода, деленные на прошедшие дни, дают ваш темп. Если темп выше плана, бюджет на оставшиеся дни нужно уменьшить уже сейчас, пока это несколько сотен рублей в день, а не вся последняя неделя.",
   "Кубыш делает это сам. После каждой траты он пересчитывает бюджет на завтра, показывает запас в днях до получки и темп периода. Если к концу периода денег не хватает, это видно сразу, а не 23-го числа."]),
  ("Когда проблема не в тратах",[
   "Если после всех шагов бюджет на день все равно меньше, чем нужно на еду и проезд, проблема в соотношении дохода и обязательных платежей. Когда обязательные платежи забирают больше 60–70% дохода, учет трат сам по себе не поможет.",
   "В этом случае стоит пересмотреть крупные статьи: рефинансировать кредит под меньшую ставку, обсудить сроки с арендодателем, пересобрать тарифы связи и подписки. Иногда честный вывод в том, что нужен дополнительный доход. Это нормальный вывод, а не поражение.",
   "Если долги растут быстрее, чем вы их гасите, обратитесь за бесплатной консультацией по финансовой грамотности или к специалисту по долгам. Чем раньше, тем больше вариантов."])],
 "faq":[
  ("Что делать, если не хватает денег до зарплаты?","Посчитайте деньги до получки, вычтите обязательные платежи и разделите остаток на дни. Перенесите необязательные траты, используйте кешбэк и баллы, не берите займы до зарплаты. В следующую получку сначала оплатите обязательное и отложите небольшой резерв."),
  ("Как дожить до зарплаты, если осталось мало денег?","Купите продукты на неделю по списку, на эти дни откажитесь от доставки и такси, проверьте баллы и кешбэк, верните или продайте ненужные вещи. Главное, знать сумму на день и сверяться с ней."),
  ("Почему деньги заканчиваются раньше зарплаты?","Чаще всего бюджет считается по календарю, а не по получкам, обязательные платежи не отложены заранее, а мелкие траты не видны. Размер зарплаты влияет меньше, чем кажется."),
  ("Стоит ли брать займ до зарплаты?","Лучше нет. Ставки по таким займам в пересчете на год измеряются сотнями процентов, а в день получки долг нужно вернуть, и денег на новый период снова не хватает."),
  ("Сколько нужно отложить, чтобы не было дефицита перед зарплатой?","Резерв размером с недельные траты, обычно 5–15 тысяч рублей, закрывает последнюю неделю. Дальше его можно наращивать до подушки безопасности в 3–6 месяцев обязательных расходов."),
  ("Как распределить зарплату, чтобы хватало до следующей?","В день получки сначала обязательные платежи до следующей получки, потом резерв и цели, а остаток на жизнь делите на дни. Аванс и зарплату считайте отдельными периодами."),
  ("Есть ли приложение, которое показывает, хватит ли денег до зарплаты?","Кубыш для iPhone показывает бюджет на сегодня, запас в днях до следующей получки и темп трат. Первый период до получки бесплатный, траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами.")],
 "related":["kak-raspredelit-zarplatu","skolko-mozhno-tratit","finansovaya-podushka"]}


PAGES["kuda-polozhit-dengi-pod-procent"] = {
 "published":"2026-10-15", "modified":"2026-10-15",
 "title":"Куда положить деньги под процент на цель: вклад, накопительный счет или лестница вкладов",
 "desc":"Куда положить накопления под процент и не потерять доступ к деньгам к дате цели: вклад или накопительный счет, лестница вкладов, страхование АСВ, налог на проценты. Калькулятор дохода.",
 "h1":"Куда положить деньги под процент, если копите на цель",
 "lead":"Накопления на карте для трат не приносят дохода и незаметно растрачиваются. Но и «положить на вклад повыгоднее» не всегда правильный ответ: важно, когда деньги понадобятся. Разбираем, как выбрать между вкладом и накопительным счетом под срок цели, что такое лестница вкладов и как посчитать доход.",
 "answer":"Выбирайте по сроку цели. Подушку безопасности и деньги, которые могут понадобиться в любой момент, держите на накопительном счете. Деньги на цель с понятной датой кладите на вклад, который заканчивается до этой даты. Если целей несколько или срок длинный, разбейте сумму на несколько вкладов с разными сроками, это лестница вкладов. В одном банке держите не больше суммы, застрахованной АСВ.",
 "tool":"deposit",
 "app":{"title":"Кубыш подбирает вклады под сроки целей","img":"deposits-1-7.webp","alt":"Накопления в Кубыше: вклады и счета под сроки целей",
        "points":["Для каждой цели видно, куда положить деньги, чтобы успеть к дате","Доход с накоплений в рублях в месяц на вашу сумму","Несколько банков на выбор, переход в банк одним касанием","Кубыш не переводит деньги: вклад вы открываете сами в своем банке"]},
 "sources":[("Агентство по страхованию вкладов","https://www.asv.org.ru/"),("ФНС России: налог на доходы физических лиц","https://www.nalog.gov.ru/")],
 "sections":[
  ("Главное правило: срок денег важнее ставки",[
   "Самая частая ошибка при выборе вклада: смотреть только на процент. Вклад под высокую ставку на год бесполезен, если деньги на отпуск нужны через 5 месяцев. При досрочном закрытии банк обычно пересчитывает проценты по минимальной ставке, и почти весь доход теряется.",
   "Поэтому сначала ответьте на вопрос «когда мне понадобятся эти деньги», и только потом выбирайте ставку. У каждой суммы свой срок: подушка безопасности может понадобиться завтра, отпуск через полгода, первоначальный взнос через три года."]),
  ("Вклад или накопительный счет",[
   '<table class="data"><tr><th></th><th>Вклад</th><th>Накопительный счет</th></tr><tr><td>Ставка</td><td>фиксирована на весь срок</td><td>банк может изменить</td></tr><tr><td>Снять деньги</td><td>досрочно обычно с потерей процентов</td><td>в любой момент</td></tr><tr><td>Пополнить</td><td>зависит от условий вклада</td><td>в любой момент</td></tr><tr><td>Подходит для</td><td>цели с понятной датой</td><td>подушки и денег «на всякий случай»</td></tr><tr><td>Страхование АСВ</td><td>да</td><td>да</td></tr></table>',
   "Накопительный счет удобен для денег, которые могут понадобиться в любой момент. Проценты начисляются на остаток, снять можно без потерь. Минус: ставку банк может снизить, а у части счетов повышенный процент действует только первые месяцы или на ограниченную сумму. Перед открытием проверьте, как начисляются проценты: на минимальный остаток за месяц или на ежедневный.",
   "Вклад фиксирует ставку на срок. Это выгодно, когда ставки снижаются: вы сохраняете доходность, даже если банк уже предлагает меньше. Минус в негибкости: досрочное снятие почти всегда стоит процентов."]),
  ("На что смотреть в условиях вклада и счета",[
   "Срок и дата окончания. Вклад должен закончиться раньше, чем понадобятся деньги, с запасом в 2–4 недели.",
   "Капитализация. Если проценты прибавляются к сумме каждый месяц, итоговый доход выше, чем при выплате в конце срока.",
   "Пополнение и частичное снятие. Для цели, на которую вы откладываете с каждой зарплаты, удобнее вклад с пополнением или накопительный счет.",
   "Условия повышенной ставки. Часто она действует только для новых денег, при подписке банка или при тратах по карте. Посчитайте доход без этих условий, если не уверены, что будете их выполнять.",
   "Ограничения по сумме. У накопительных счетов повышенный процент нередко начисляется только до определенного остатка."]),
  ("Что такое лестница вкладов",[
   "Лестница вкладов позволяет получить ставку вклада и при этом не замораживать все деньги на один срок. Сумму делят на несколько частей и кладут на вклады с разными сроками, например на 3, 6, 9 и 12 месяцев.",
   '<table class="data"><tr><th>Часть</th><th>Сумма</th><th>Срок вклада</th></tr><tr><td>1</td><td>100 000 ₽</td><td>3 месяца</td></tr><tr><td>2</td><td>100 000 ₽</td><td>6 месяцев</td></tr><tr><td>3</td><td>100 000 ₽</td><td>9 месяцев</td></tr><tr><td>4</td><td>100 000 ₽</td><td>12 месяцев</td></tr></table>',
   "Каждые три месяца один вклад заканчивается. Если деньги не нужны, его открывают заново на самый длинный срок лестницы. Через год все вклады длинные, а один из них все равно заканчивается каждые три месяца.",
   "Для целей лестница строится проще: срок каждого вклада привязывают к дате конкретной цели. Деньги на отпуск в июле кладут на вклад, который заканчивается в июне, а деньги на первоначальный взнос на более длинный срок."]),
  ("Шаги: как разложить накопления по целям",[
   "Выпишите цели с суммой и датой: подушка, отпуск, крупная покупка, первоначальный взнос.",
   "Подушку оставьте на накопительном счете: она должна быть доступна за день.",
   "Для каждой цели с датой выберите вклад, который заканчивается за 2–4 недели до нее.",
   "Если до цели больше года, рассмотрите лестницу из нескольких вкладов, чтобы не потерять доход при изменении планов.",
   "Проверьте, что в одном банке у вас не больше суммы, застрахованной АСВ.",
   "Запишите даты окончания вкладов, чтобы вовремя решить, продлить вклад или забрать деньги."]),
  ("Сколько принесут накопления: пример",[
   "Допустим, у вас 300 000 ₽: 120 000 ₽ подушки и 180 000 ₽ на отпуск через 7 месяцев. Ставки в таблице приведены для примера, актуальные смотрите на сайтах банков.",
   '<table class="data"><tr><th>Деньги</th><th>Где</th><th>Ставка для примера</th><th>Доход</th></tr><tr><td>Подушка 120 000 ₽</td><td>накопительный счет</td><td>12% годовых</td><td>около 1 200 ₽ в месяц</td></tr><tr><td>Отпуск 180 000 ₽</td><td>вклад на 6 месяцев</td><td>15% годовых</td><td>около 13 500 ₽ за срок</td></tr><tr class="total"><td>Итого за полгода</td><td></td><td></td><td>около 20 700 ₽</td></tr></table>',
   "Если те же деньги лежат на карте для трат, доход нулевой, а часть суммы почти наверняка уйдет на текущие расходы.",
   "Проценты по вкладу без капитализации считаются так: сумма × ставка × срок в месяцах / 12. С ежемесячной капитализацией доход чуть выше, потому что проценты начисляются и на уже начисленные проценты. Посчитать свою сумму можно в калькуляторе выше."]),
  ("Безопасность: страхование вкладов и выбор банка",[
   "Вклады и накопительные счета физических лиц в российских банках застрахованы Агентством по страхованию вкладов. Если у банка отзовут лицензию, АСВ вернет деньги вместе с начисленными процентами в пределах 1,4 млн ₽ на одного человека в одном банке. Для отдельных жизненных ситуаций, например денег от продажи жилья, лимит выше.",
   "Поэтому крупные накопления лучше распределять между несколькими банками так, чтобы в каждом сумма вместе с процентами не превышала лимит.",
   "Проверьте, что банк участвует в системе страхования вкладов: список есть на сайте АСВ. Повышенная ставка в малоизвестном банке не стоит риска, если сумма больше страхового лимита."]),
  ("Налог на проценты по вкладам",[
   "С процентов по вкладам и накопительным счетам платится НДФЛ, но не со всей суммы. Необлагаемый доход за год считается так: 1 млн ₽, умноженный на максимальную ключевую ставку Банка России за этот год. Налог берется только с процентов сверх этой суммы.",
   "Налог рассчитывает налоговая служба по данным банков, подавать декларацию не нужно. Для большинства накоплений на цели в несколько сотен тысяч рублей проценты укладываются в необлагаемую сумму."]),
  ("Куда не стоит класть деньги на цель",[
   "Акции и фонды. Для целей на срок до 3 лет риск слишком велик: рынок может просесть именно тогда, когда деньги понадобятся.",
   "Карта для трат. Деньги не приносят дохода и незаметно растворяются в текущих расходах.",
   "Наличные дома. Не приносят дохода, обесцениваются инфляцией и ничем не защищены.",
   "Предложения с обещанной высокой доходностью от неизвестных компаний. Если доход заметно выше ставок по вкладам в крупных банках, риск почти наверняка выше заявленного."]),
  ("Как это делает Кубыш",[
   "Кубыш знает ваши цели, их суммы и даты. Для каждой цели он показывает, куда положить деньги, чтобы успеть к дате: подушку на счет с доступом в любой момент, деньги на цель с датой на вклад подходящего срока. Сразу видно, сколько это принесет в рублях в месяц на вашу сумму.",
   "Кубыш не переводит и не хранит деньги. Вклад вы открываете сами в своем банке, а приложение держит план и напоминает, на что предназначена каждая сумма."])],
 "faq":[
  ("Куда положить деньги под процент?","Если деньги могут понадобиться в любой момент, на накопительный счет. Если есть дата, когда они понадобятся, на вклад со сроком, который заканчивается до этой даты. Выбирайте банки, участвующие в системе страхования вкладов."),
  ("Что выгоднее, вклад или накопительный счет?","Вклад обычно дает ставку выше и фиксирует ее на срок, но досрочное снятие стоит процентов. Накопительный счет гибче. Для подушки безопасности лучше счет, для цели с датой вклад."),
  ("Что такое лестница вкладов?","Способ разбить сумму на несколько вкладов с разными сроками, например 3, 6, 9 и 12 месяцев. Часть денег регулярно становится доступной, а остальные продолжают приносить доход по ставке вклада."),
  ("Как подобрать вклад под цель?","Посмотрите на дату цели и выберите вклад, который заканчивается за 2–4 недели до нее. Сравните ставки в нескольких банках с учетом капитализации и условий пополнения. Кубыш подбирает вклады под сроки целей сам."),
  ("Какую сумму страхует АСВ?","До 1,4 млн ₽ вместе с процентами на одного человека в одном банке. Для отдельных жизненных ситуаций, например денег от продажи жилья, лимит выше."),
  ("Нужно ли платить налог с процентов по вкладу?","Только с процентов сверх необлагаемой суммы: 1 млн ₽, умноженный на максимальную ключевую ставку Банка России за год. Налог рассчитывает налоговая служба, декларацию подавать не нужно."),
  ("Можно ли хранить подушку безопасности на вкладе?","Часть, которую точно не понадобится трогать в ближайшие месяцы, можно. Основную часть лучше держать на накопительном счете, чтобы снять деньги за день без потери процентов.")],
 "related":["finansovaya-podushka","kak-kopit-dengi","prilozhenie-kopilka"]}


PAGES["finansovyy-stress"] = {
 "published":"2026-09-15", "modified":"2026-10-15",
 "title":"Тревога из-за денег: как перестать переживать и вернуть спокойствие",
 "desc":"Финансовая тревожность и стресс из-за денег: откуда берутся, почему не проходят с ростом зарплаты, как перестать переживать за 7 дней и что делать со страхом остаться без денег.",
 "h1":"Тревога из-за денег: почему она не проходит с ростом зарплаты и как вернуть спокойствие",
 "lead":"Переживать из-за денег можно и с хорошей зарплатой. Тревогу вызывает не сумма на карте, а неизвестность: хватит ли до получки, можно ли это купить, успеете ли к цели. Разбираем, откуда берется финансовая тревога, как отличить ее от реальной проблемы с деньгами и что помогает уже на этой неделе.",
 "answer":"Финансовую тревогу снижает не экономия, а ясность. Нужно знать три вещи: сколько оптимально потратить сегодня, хватит ли денег до следующей зарплаты и когда вы достигнете своих целей. Плюс небольшой запас, который убирает страх перед непредвиденным. Когда эти ответы есть, траты перестают быть поводом для внутреннего спора.",
 "app":{"title":"Кубыш: спокойствие вместо пересчетов в голове","img":"insight-1-7.webp","alt":"Инсайт дня в Кубыше: идешь с запасом, темп периода и хватит ли до получки",
        "points":["Сколько оптимально потратить сегодня, одной цифрой","На сколько дней хватит денег до зарплаты","Темп: идете в плюс или в минус к концу периода","Утром короткий план, вечером итог дня в уведомлении"]},
 "sections":[
  ("Что такое финансовая тревожность",[
   "Финансовая тревожность это постоянное беспокойство о деньгах, которое мало зависит от их количества. Человек проверяет баланс несколько раз в день, пересчитывает в голове каждую покупку, чувствует вину за траты и при этом не может ответить, сколько у него на самом деле свободных денег.",
   "Это не то же самое, что нехватка денег. Нехватка решается доходом или сокращением обязательных платежей. Тревога решается ясностью: она уходит, когда появляется понятный план и ответ на вопрос «что будет дальше».",
   "Тревога из-за денег очень распространена. В нашем опросе людей с регулярным доходом самым частым желанием было не «больше зарабатывать» и не «научиться инвестировать», а «меньше переживать из-за денег». Его выбрали почти половина ответивших."]),
  ("Почему тревога не проходит с ростом дохода",[
   "С ростом зарплаты растут и траты, а неизвестность остается прежней. Человек с доходом 150 тысяч так же не знает, можно ли купить вещь за 10 тысяч, как и человек с доходом 50 тысяч.",
   "Тревогу усиливают два плохих выхода из неизвестности. Первый: тратить с чувством вины и на всякий случай во всем себя ограничивать. Второй: перестать об этом думать и не копить вообще. Оба не работают: первый выматывает, второй оставляет без запаса, и тревога возвращается при первой неожиданной трате."]),
  ("Откуда берется тревога: четыре источника",[
   "Неизвестность ближайших недель. Непонятно, хватит ли денег до зарплаты и сколько оптимально потратить сегодня. Это самый частый источник, и он лучше всего поддается плану.",
   "Нет запаса. Любая внеплановая трата, будь то ремонт, лечение или подарок, становится угрозой, потому что ее нечем покрыть.",
   "Долги. Платежи по кредитам и кредиткам создают ощущение, что деньги принадлежат банку раньше, чем пришли на карту.",
   "Далекие цели без даты. Хочется квартиру, отпуск, подушку, но непонятно, когда это станет реальным. Каждая трата сегодня кажется кражей у будущего."]),
  ("Признаки финансовой тревоги",[
   "Вы проверяете баланс по несколько раз в день, но все равно не понимаете, сколько оптимально потратить.",
   "Каждая покупка сопровождается пересчетом в голове и сомнением.",
   "В конце месяца непонятно, куда ушли деньги.",
   "Цели откладываются, хотя деньги вроде бы есть.",
   "Вы избегаете смотреть в банковское приложение или открывать письма от банка.",
   "После крупной покупки долго чувствуете вину, даже если она была запланирована.",
   "Если узнали себя в трех и более пунктах, дело скорее в отсутствии плана, чем в размере дохода."]),
  ("Страх остаться без денег",[
   "Страх остаться без денег обычно про конкретный сценарий: потерять работу, заболеть, столкнуться с крупной тратой. Его снижает не абстрактное «больше копить», а цифра: на сколько месяцев вам хватит запаса, если доход пропадет.",
   "Посчитайте обязательные расходы за месяц: жилье, кредиты, еда, коммунальные услуги, связь, проезд. Подушка на 3 месяца таких расходов закрывает большинство неприятных сценариев. Даже первые 10–20 тысяч заметно меняют ощущение: неожиданная трата перестает быть катастрофой.",
   "Важно видеть прогресс. Когда понятно, что подушка будет собрана, например, к марту, страх сменяется планом с датой."]),
  ("Чувство вины за траты",[
   "Вина появляется, когда трата не вписана ни в какой план. Тогда любая покупка, от кофе до кроссовок, кажется ошибкой, потому что непонятно, у чего она отнимает деньги.",
   "Работает обратный подход: не запрещать, а разрешать в пределах плана. Если обязательные платежи и взнос на цели уже отложены, все остальное можно тратить спокойно. Когда видно, что сегодня оптимально потратить 1 500 ₽, кофе перестает быть предметом внутреннего спора.",
   "Бюджет должен подстраиваться под жизнь, а не жизнь под бюджет. Вчера потратили больше, значит сегодня лимит чуть меньше. Неделя прошла с запасом, значит этот запас стоит потратить на себя."]),
  ("Шаги: план на 7 дней, чтобы меньше переживать",[
   "День 1. Посчитайте обязательные платежи до следующей зарплаты. Это деньги, которые уже не ваши, и от этого становится легче.",
   "День 2. Определите деньги на жизнь и бюджет на день: деньги после обязательных платежей, деленные на дни до получки.",
   "День 3. Решите, сколько откладывать с каждой получки. Начните с 5–10% дохода, даже если кажется, что это мало.",
   "День 4. Запишите 1–3 цели с суммой и желаемой датой: подушка, отпуск, крупная покупка.",
   "День 5. Посмотрите, куда ушли деньги за прошлый период, и выберите одну категорию, которую хотите держать в рамках. Одну, не больше.",
   "День 6. Проживите день, сверяясь только с бюджетом на день. Не пересчитывайте в голове весь месяц.",
   "День 7. Сравните, как было и как стало. Если цифра на день есть, а тревоги меньше, план работает. Дальше достаточно сверяться с ним каждый день."]),
  ("Как говорить о деньгах с близкими",[
   "Тревога из-за денег часто усиливается молчанием. Партнер не знает, что вы переживаете, траты обсуждаются только после того, как деньги ушли, и любой разговор о покупке превращается в спор.",
   "Помогает договориться не о каждой трате, а о правилах: какие платежи общие, сколько каждый откладывает на общие цели, какая сумма в день или неделю у каждого своя. Когда правила есть, личные траты в их пределах не требуют объяснений.",
   "Разговор проще начинать с цели, а не с проблемы. Не «мы слишком много тратим», а «хочу, чтобы к лету у нас был запас на три месяца, давай посчитаем, сколько для этого откладывать с каждой зарплаты»."]),
  ("Почему запреты не помогают",[
   "Жесткая экономия держится несколько дней, а потом срывается в крупную трату, после которой тревога только сильнее.",
   "Запреты еще и отнимают то, ради чего вообще нужны деньги: встречи, поездки, маленькие радости. Финансы не про экономию и бухгалтерию, а про спокойную жизнь с целями и планом.",
   "Учет ради учета тоже не помогает. Таблица, которая показывает, куда ушли деньги, не отвечает на вопрос, что делать сегодня. Тревогу снимает взгляд вперед: сколько можно сейчас и что будет к зарплате."]),
  ("Когда стоит обратиться за помощью",[
   "Если долги растут, а платежи по кредитам занимают больше половины дохода, одного планирования мало. Стоит обратиться за бесплатной консультацией по финансовой грамотности, например через проекты Банка России, или к специалисту по долгам.",
   "Если тревога мешает спать и работать, это повод поговорить с психологом. Финансовый план помогает, но не заменяет помощь, когда она нужна."]),
  ("Как помогает Кубыш",[
   "Кубыш создан ровно под эту задачу: меньше переживать из-за денег. Каждый день он показывает, сколько оптимально потратить сегодня, на сколько дней хватит денег до зарплаты и успеваете ли вы к целям.",
   "Он не красит экран в красный за ресторан и не читает морали. Если вы идете с запасом, он так и говорит: запас можно спокойно потратить на себя. Если плану стало теснее, он пересчитывает бюджет на завтра, а не стыдит за вчера."])],
 "faq":[
  ("Почему я переживаю из-за денег, даже когда они есть?","Тревогу вызывает не сумма, а неизвестность: хватит ли до зарплаты и можно ли потратить сейчас. Ее снимает понятный план и бюджет на день."),
  ("Как перестать переживать из-за денег?","Посчитайте обязательные платежи, бюджет на день и соберите небольшой запас. Запишите цели с датами. Когда видно, что будет дальше, тревога снижается."),
  ("Что такое финансовая тревожность?","Постоянное беспокойство о деньгах, которое мало зависит от размера дохода: пересчеты в голове, чувство вины за траты, избегание банковского приложения."),
  ("Как справиться со страхом остаться без денег?","Посчитайте, на сколько месяцев хватит запаса при потере дохода, и начните подушку безопасности. Даже 10–20 тысяч резерва заметно снижают страх, а дата, к которой подушка будет собрана, превращает страх в план."),
  ("Как перестать чувствовать вину за траты?","Отложите обязательные платежи и взнос на цели в день получки, а остальное разрешите себе тратить в пределах бюджета на день. Трата внутри плана не повод для вины."),
  ("Поможет ли экономия от тревоги?","Жесткая экономия обычно усиливает тревогу из-за срывов. Помогает план, в котором траты разрешены в пределах бюджета."),
  ("Сколько нужно денег, чтобы не переживать?","Дело не в сумме. Но подушка безопасности на 3–6 месяцев обязательных расходов заметно снижает тревогу у большинства людей."),
  ("Какое приложение помогает меньше переживать из-за денег?","Кубыш на iPhone показывает бюджет на день, запас до зарплаты и прогноз по целям, спокойным тоном и без запретов. Первый период до получки бесплатный.")],
 "related":["ne-hvataet-deneg-do-zarplaty","finansovaya-podushka","skolko-mozhno-tratit"]}

PAGES["kak-nakopit-bez-stressa"] = {
 "published":"2026-10-24", "modified":"2026-10-24",
 "title":"Как накопить деньги без стресса: план с зарплаты, который выдерживает обычную жизнь",
 "desc":"Как копить деньги без стресса и чувства вины: почему накопления утекают, сколько откладывать с зарплаты 60, 80 и 120 тысяч, с чего начать подушку и что делать, если сорвались.",
 "h1":"Как накопить деньги без стресса и не сорваться через месяц",
 "lead":"Копить тяжело не из-за маленькой зарплаты, а из-за постоянного напряжения: каждая покупка кажется кражей у будущего, а любая неожиданность съедает отложенное. Разбираем, почему накопления утекают, как устроить план, который выдерживает обычную жизнь, и что делать, если вы все-таки сорвались.",
 "answer":"Копить без стресса помогает не жесткая экономия, а порядок. В день зарплаты сначала отложите посильную сумму и деньги на обязательные платежи, а остальное делите на дни до следующей получки. Начните с подушки на один месяц расходов, дайте каждой цели сумму и дату, а внеплановые траты заложите в план заранее.",
 "app":{"title":"Кубыш: копить без стресса, с планом на каждую получку","img":"goals-1-7.webp","alt":"Цели в Кубыше: подушка безопасности и цели с датами, когда они будут накоплены",
        "points":["Подушка и цели с датой, когда вы их накопите","Маршрут по получкам: сколько отложить, сколько на платежи и на жизнь","Бюджет на сегодня, чтобы хватило до зарплаты","Изменился план: Кубыш пересчитывает сроки, а не стыдит"]},
 "tool":"savings",
 "sections":[
  ("Почему копить так тяжело",[
   "Обычно копить мешает не сумма зарплаты, а неизвестность. Непонятно, хватит ли денег до получки, можно ли позволить себе покупку и не сломает ли она все остальное. В такой ситуации отложить деньги страшно: вдруг они понадобятся через неделю.",
   "Из этой неизвестности люди выходят двумя способами, и оба плохие. Первый: тратить с чувством вины и на всякий случай во всем себя ограничивать. Такая экономия держится несколько недель и заканчивается срывом. Второй: перестать думать о деньгах и не копить вообще. Тогда любая неожиданная трата превращается в кредитку или займ.",
   "Механизм один и тот же при зарплате 40 тысяч и при зарплате 200 тысяч. Поэтому копить без стресса учит не столько экономия, сколько понятный план: что отложено, что уже занято обязательными платежами и сколько оптимально тратить каждый день."]),
  ("Почему накопления утекают",[
   "Самая частая история в наших опросах и интервью: деньги откладывали, а потом потратили на что-то другое. Причем отдельный счет от этого почти не защищает. Утекают накопления обычно по четырем причинам.",
   "Копится остаток, а не взнос. Если откладывать то, что осталось в конце месяца, отложить обычно нечего: деньги тратятся до последнего рубля, потому что их видно на карте.",
   "Крупная трата не заложена заранее. День рождения, отпуск, страховка, зимняя резина, подарки к Новому году известны за месяцы, но в план не попадают. Когда они наступают, деньги берутся из накоплений.",
   "У цели нет даты. «Когда-нибудь накоплю на квартиру» не держит: каждая сегодняшняя покупка выигрывает у далекой цели без срока.",
   "Нет подушки. Если любая поломка или лечение оплачивается из денег на цель, цель будет откатываться назад снова и снова. Поэтому начинать стоит с небольшого запаса, а не с самой желанной цели."]),
  ("Шаги: как начать копить без стресса",[
   "В день зарплаты отложите обязательные платежи до следующей получки: аренду или ипотеку, кредиты, связь, коммунальные услуги. Эти деньги уже не ваши, и от этого становится спокойнее.",
   "Сразу после этого переведите взнос на накопления. Начните с 5–10% дохода, даже если кажется, что это мало. Важнее регулярность, чем сумма.",
   "Остаток разделите на дни до следующей зарплаты. Получится бюджет на день: ориентир, с которым каждая покупка перестает быть внутренним спором.",
   "Первая цель: подушка на один месяц обязательных расходов. Она защищает все остальные цели от неожиданностей.",
   "Запишите 1–3 цели с суммой и желаемой датой: отпуск, ремонт, телефон, первоначальный взнос. Посчитайте, сколько откладывать на каждую в месяц.",
   "Заложите известные крупные траты: подарки, отпуск, страховку. Если их не видно в плане, они придут за накоплениями.",
   "Раз в период сверяйте план с фактом и пересчитывайте даты. План, который подстраивается под жизнь, живет дольше идеального."]),
  ("Сколько откладывать с зарплаты: пример на 60, 80 и 120 тысяч",[
   "Универсального процента нет: откладывать стоит столько, чтобы это не ломало жизнь между зарплатами. Ниже три примера, суммы округлены.",
   "Зарплата 60 000 ₽ (аванс 25 000 и зарплата 35 000). Обязательные платежи 30 000 ₽. Откладываем 5%, то есть 3 000 ₽ в месяц. Подушка на один месяц обязательных расходов, 30 000 ₽, соберется примерно за 10 месяцев. На жизнь остается около 27 000 ₽, это примерно 900 ₽ в день.",
   "Зарплата 80 000 ₽. Обязательные платежи 38 000 ₽. Откладываем 10%, 8 000 ₽ в месяц. Подушка на месяц, 38 000 ₽, будет примерно через 5 месяцев, после этого те же 8 000 ₽ можно направить на отпуск. На жизнь около 34 000 ₽, примерно 1 100 ₽ в день.",
   "Зарплата 120 000 ₽. Обязательные платежи 55 000 ₽. Откладываем 15%, 18 000 ₽ в месяц. Подушка на три месяца, 165 000 ₽, соберется примерно за 9–10 месяцев. На жизнь около 47 000 ₽, примерно 1 550 ₽ в день.",
   "Если после взноса бюджет на день получается некомфортно маленьким, уменьшите взнос, а не отказывайтесь от него. Сорваться через месяц с 15% хуже, чем год откладывать по 5%. Свой взнос под цель и срок посчитайте в калькуляторе выше."]),
  ("Подушка первой, цели потом",[
   "Подушка безопасности не очередная цель в списке, а защита для всех остальных. Пока ее нет, любая неожиданная трата оплачивается из денег на отпуск или квартиру, и прогресс по целям откатывается назад. Это главный источник ощущения, что копить бесполезно.",
   "Начните с подушки на один месяц обязательных расходов, потом доведите до трех. Цели можно копить параллельно, но первые взносы лучше отдавать подушке: так любая следующая неожиданность перестает быть катастрофой.",
   '<p>Сколько именно нужно и где ее держать, разбираем отдельно: <a href="/finansovaya-podushka/">финансовая подушка безопасности</a>.</p>']),
  ("Как копить, если зарплата небольшая",[
   "При небольшой зарплате работает принцип «немного, но всегда». 1–3% дохода в день получки лучше, чем 20% раз в полгода. Сумма вырастет вместе с привычкой и доходом.",
   "Направляйте в накопления разовые деньги: премии, налоговый вычет, кешбэк, возвраты, подарки деньгами. Они не заложены в повседневный бюджет, поэтому их отсутствие на карте почти не чувствуется.",
   "Не начинайте с запретов на все подряд. Выберите одну заметную статью, например доставку еды или такси, и держите ее в рамках. Остальное тратьте спокойно в пределах бюджета на день.",
   '<p>Если денег регулярно не хватает до зарплаты, сначала стоит закрыть этот разрыв, а потом наращивать накопления: <a href="/ne-hvataet-deneg-do-zarplaty/">что делать, если не хватает денег до зарплаты</a>.</p>']),
  ("Что делать, если сорвались и потратили накопления",[
   "Срыв не означает, что копить не получается. Это означает, что в плане не было места для этой траты. Разберите, что случилось: неожиданность, известная трата, которую забыли заложить, или усталость от слишком жестких рамок.",
   "Пересчитайте дату цели вместо того, чтобы ругать себя. Цель сдвинулась на месяц, а не исчезла. Видеть новую дату полезнее, чем держать в голове чувство провала.",
   "Договоритесь с собой о правиле заранее. Например, можно один раз в квартал пропустить взнос, если месяц выдался тяжелым. Такое правило защищает накопления лучше, чем обещание никогда не срываться.",
   "Если в следующем периоде остался запас, верните часть в накопления. Не обязательно все сразу: важно вернуться к регулярным взносам."]),
  ("Как не чувствовать вину за траты, пока копите",[
   "Вина появляется, когда трата не вписана в план и непонятно, у чего она отнимает деньги. Если взнос на цели и обязательные платежи уже отложены в день зарплаты, все, что внутри бюджета на день, тратится спокойно: оно уже ни у кого не отнимает.",
   "Хорошо работает простое правило: сэкономили за неделю, решите осознанно, что сделать с запасом. Часть можно отправить в накопления, часть потратить на себя. Радость от денег не враг накоплений, а причина, по которой план не бросают.",
   '<p>Подробнее о том, откуда берется тревога из-за денег и как ее снизить: <a href="/finansovyy-stress/">тревога из-за денег</a>.</p>']),
  ("Где хранить накопления",[
   "Деньги на цели лучше держать отдельно от карты, с которой вы тратите каждый день: так они не попадают в «кажется, у меня еще есть». Подушке нужен быстрый доступ, поэтому ее обычно держат на накопительном счете. Для цели с понятным сроком подходит вклад на этот срок.",
   '<p>Как выбрать между вкладом и накопительным счетом под срок каждой цели: <a href="/kuda-polozhit-dengi-pod-procent/">куда положить деньги под процент</a>. Общий план накоплений и примеры целей: <a href="/kak-kopit-dengi/">как накопить деньги с зарплаты</a>.</p>',
   "Это общая логика, а не индивидуальная рекомендация: условия банков и ставки меняются, сверяйтесь с сайтом банка."]),
  ("Как помогает Кубыш",[
   "Кубыш сделан ровно для этого: помочь накопить на подушку и цели без стресса. Вы указываете, на что копите, и приложение показывает, когда вы туда дойдете, и строит план на каждую получку: сколько отложить, сколько на обязательные платежи и сколько на жизнь.",
   "Каждый день Кубыш подсказывает, сколько оптимально потратить сегодня, чтобы хватило до зарплаты и цели не сдвинулись. Перед крупной покупкой можно спросить, как она повлияет на сроки целей. Если неделя прошла с запасом, Кубыш предложит выбрать: потратить его на выходные или отправить в накопления.",
   "Траты подтягиваются из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка. Из других банков они записываются из пушей и СМС, еще их можно внести скриншотом или вручную. Финансовые расчеты выполняются на телефоне. Первый период до получки бесплатный."])],
 "faq":[
  ("Как начать копить деньги, если никогда не получалось?","Начните с маленького регулярного взноса в день зарплаты: 3–5% дохода. Откладывайте его сразу, до трат, а не в конце месяца. Первая цель: подушка на один месяц обязательных расходов. Когда взнос становится привычкой, его можно увеличить. Важнее не размер суммы, а то, что накопления не зависят от остатка на карте и настроения в конце месяца."),
  ("Сколько процентов зарплаты откладывать?","Ориентир 10% дохода, но начинать можно с 3–5%. Правильная сумма та, с которой бюджет на день до следующей зарплаты остается комфортным. Если после взноса жить тяжело, уменьшите его, а не отказывайтесь совсем. Когда соберется подушка или вырастет доход, процент можно поднять, например до 15–20% при зарплате от 120 тысяч."),
  ("Почему у меня не получается копить?","Чаще всего из-за того, что откладывается остаток, а не взнос, у целей нет даты, а известные крупные траты вроде подарков и отпуска не заложены в план. Тогда накопления каждый раз уходят на неожиданности. Помогает порядок: в день зарплаты сначала обязательные платежи и взнос, затем бюджет на день, а крупные траты заранее в плане."),
  ("Что копить первым: подушку или цель?","Сначала небольшую подушку на один месяц обязательных расходов. Пока ее нет, любая поломка или лечение оплачивается из денег на цель, и прогресс откатывается назад. После первого месяца запаса можно копить на цели параллельно, постепенно доводя подушку до трех месяцев расходов."),
  ("Как не тратить накопления?","Держите их отдельно от карты для повседневных трат, дайте каждой цели сумму и дату и заложите в план известные крупные траты. Полезно заранее договориться с собой о правиле на тяжелый месяц, например пропустить один взнос, а не забирать уже накопленное. Тогда срыв не обнуляет цель, а только сдвигает дату."),
  ("Как копить, если зарплата маленькая?","Откладывайте 1–3% дохода, но каждую получку, и направляйте в накопления разовые деньги: премии, вычеты, кешбэк. Держите в рамках одну заметную статью расходов вместо запретов на все. Если денег не хватает до зарплаты, сначала закройте этот разрыв: накопления без запаса до получки быстро уходят на повседневные траты."),
  ("Какое приложение поможет копить без стресса?","Кубыш для iPhone. Он строит план на каждую получку, показывает, когда вы накопите на подушку и каждую цель, и каждый день подсказывает, сколько оптимально потратить, чтобы хватило до зарплаты. Траты подтягиваются из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка или со скриншота. Первый период до получки бесплатный.")],
 "related":["kak-kopit-dengi","finansovaya-podushka","finansovyy-stress"]}


# Перелинковка с новыми страницами
_kr = PAGES["kak-raspredelit-zarplatu"]
_kr["modified"] = "2026-10-15"
_kr["sections"] = [(h, ps + ['<p>Подробный план на ближайшие дни и как выйти из круга займов: <a href="/ne-hvataet-deneg-do-zarplaty/">что делать, если не хватает денег до зарплаты</a>.</p>'] if h.startswith("Что делать, если не хватает") else ps) for h, ps in _kr["sections"]]
_fp = PAGES["finansovaya-podushka"]
_fp["modified"] = "2026-10-15"
_fp["sections"] = [(h, ps + ['<p>Как выбрать между вкладом и накопительным счетом под срок каждой цели и что такое лестница вкладов: <a href="/kuda-polozhit-dengi-pod-procent/">куда положить деньги под процент</a>.</p>'] if h.startswith("Где хранить") else ps) for h, ps in _fp["sections"]]
_kk = PAGES["kak-kopit-dengi"]
_kk["modified"] = "2026-10-24"
_kk["sections"] = [(h, ps + ['<p>Почему накопления утекают и как копить, не срываясь через месяц: <a href="/kak-nakopit-bez-stressa/">как накопить деньги без стресса</a>.</p>'] if h.startswith("Почему не получается копить") else ps) for h, ps in _kk["sections"]]
_fs = PAGES["finansovyy-stress"]
_fs["modified"] = "2026-10-24"
_fs["sections"] = [(h, ps + ['<p>Как откладывать деньги и не чувствовать вины за траты: <a href="/kak-nakopit-bez-stressa/">как накопить деньги без стресса</a>.</p>'] if h.startswith("Чувство вины") else ps) for h, ps in _fs["sections"]]

# G4 (24.10): хвосты «как накопить на телефон» были единственным кластером с показами, страница возвращена 12.11
PAGES['kak-nakopit-na-telefon'] = {'published': '2026-09-15', 'modified': '2026-11-12', 'title': 'Как накопить на телефон: сколько откладывать и за сколько месяцев, без рассрочки', 'desc': 'Как быстро накопить на новый телефон с зарплаты: сколько откладывать в месяц, за сколько месяцев выйдет, что выгоднее рассрочки. Калькулятор и примеры для дохода 150–220 тысяч.', 'h1': 'Как накопить на телефон с зарплаты: план на 4–8 месяцев без рассрочки', 'lead': 'Новый телефон проще всего купить за свои: без переплаты, без нового платежа на год и без чувства, что зарплата уже потрачена. Ниже расчет, калькулятор и примеры, как накопить за 4–8 месяцев и не урезать жизнь.', 'answer': 'Разделите цену телефона минус то, что уже есть, на число месяцев до покупки, и откладывайте эту сумму в день зарплаты на отдельный счет. Телефон за 120 000 ₽ за 6 месяцев требует 20 000 ₽ в месяц. Если сумма не помещается в бюджет, растяните срок до 8–10 месяцев или продайте старый телефон.', 'tool': 'savings', 'app': {'title': 'Кубыш посчитает дату за вас', 'img': 'goals-1-7.webp', 'alt': 'Цели в Кубыше: сумма в месяц и дата', 'points': ['Телефон целью с суммой в месяц и датой', 'С каждой получки Кубыш советует, сколько отложить', 'Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами', 'Перед покупкой видно, как она сдвинет дату']}, 'sections': [('Сколько откладывать на телефон', ['Считайте от цены телефона с запасом 5–10%: цены меняются, плюс чехол, стекло и, возможно, наушники.', '<table class="data"><tr><th>Срок</th><th>Телефон за 120 000 ₽</th></tr><tr><td>4 месяца</td><td>30 000 ₽ в месяц</td></tr><tr><td>6 месяцев</td><td>20 000 ₽ в месяц</td></tr><tr><td>8 месяцев</td><td>15 000 ₽ в месяц</td></tr><tr><td>12 месяцев</td><td>10 000 ₽ в месяц</td></tr></table>', 'При доходе 150 000 ₽ комфортный взнос на одну цель обычно 10–15% зарплаты, то есть 15 000–22 000 ₽. Значит, реальный срок 6–8 месяцев. При доходе 220 000 ₽ телефон за 120 000 ₽ собирается за 4–5 месяцев без ощутимых ограничений.']), ('Шаги: как накопить на телефон быстро', ['Выберите модель и запишите цену с запасом 10%.', 'Вычтите, сколько уже есть и сколько выручите за старый телефон.', 'Разделите остаток на число месяцев и сверьте взнос с бюджетом в калькуляторе выше.', 'Откладывайте в день зарплаты на отдельный накопительный счет, а не на карту для трат.', 'Направьте на телефон премию или кешбэк, это сокращает срок на 1–2 месяца.', 'Перед другими крупными покупками проверьте, на сколько они сдвинут дату.']), ('Накопить или взять в рассрочку', ['Рассрочка дает телефон сразу, но превращает его в обязательный платеж на 6–24 месяца. Если в это время случится непредвиденная трата, платеж никуда не денется, и копить на подушку станет сложнее.', 'Накопить дольше, зато телефон полностью ваш, а пока копите, деньги на накопительном счете приносят проценты. Плюс вы заранее видите, что бюджет выдерживает такой взнос.', 'Компромисс: накопить половину и взять рассрочку на остаток на короткий срок. Платеж меньше и закончится быстрее.']), ('Как не сорваться, пока копите', ['Не копите «что останется». Сумма на телефон переводится в день зарплаты, тогда остальное можно тратить спокойно.', 'Смотрите на дату, а не на процент. «Телефон в мае» мотивирует сильнее, чем «накоплено 40%».', 'Если пришлось взять из накоплений, не бросайте цель, а сдвиньте дату. План не ломается, он пересчитывается.']), ('Как с этим помогает Кубыш', ['В Кубыше телефон становится целью с суммой в месяц и датой. С каждой получки Кубыш советует, сколько отложить, а траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами, так что дата всегда честная.', 'Перед любой крупной покупкой видно, на сколько она сдвинет телефон. Решение остается за вами, но оно уже не вслепую. Первый период до получки бесплатный.'])], 'faq': [('Сколько откладывать на телефон в месяц?', 'Цену телефона минус уже накопленное разделите на число месяцев. Телефон за 120 000 ₽ за 6 месяцев требует 20 000 ₽ в месяц.'), ('Как быстро накопить на телефон?', 'Откладывайте в день зарплаты, добавьте премию и деньги за старый телефон, на время копления сократите одну крупную категорию трат, например доставку.'), ('Что выгоднее: накопить на телефон или рассрочка?', 'Накопить выгоднее: нет нового обязательного платежа и переплаты, а деньги на накопительном счете приносят проценты. Рассрочка дает телефон раньше.'), ('За сколько можно накопить на айфон?', 'При доходе 150–220 тысяч и взносе 15–30 тысяч в месяц обычно за 4–8 месяцев.'), ('Где хранить деньги на телефон?', 'На отдельном накопительном счете, чтобы они не смешивались с деньгами на жизнь и приносили проценты.'), ('Какое приложение поможет накопить на телефон?', 'Кубыш на iPhone держит телефон целью с датой, советует, сколько отложить с каждой получки, и подтягивает траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка.')], 'related': ['prilozhenie-kopilka', 'kak-kopit-dengi', 'kak-nakopit-bez-stressa']}

# 12.11.2026: хвосты, по которым Вебмастер уже показывает позиции 6–9, усиливаем на своих страницах
_t = PAGES["tablica-dohodov-i-rashodov"]
_t["title"] = "Таблица доходов и расходов: шаблон Excel по дням и на месяц для личного бюджета"
_t["modified"] = "2026-11-12"
_t["sections"].insert(2, ("Таблица расходов по дням", [
 "Если хочется видеть каждый день, ведите траты на листе «Траты» с датой, а рядом держите бюджет на день из листа «Бюджет периода». Вечером сравните: потратили меньше, и завтрашний бюджет чуть больше; больше, и он чуть меньше.",
 "Для ежедневного учета удобнее 6–9 категорий: продукты, кафе и доставка, транспорт, дом, здоровье, одежда, развлечения, подарки, другое. Дробить сильнее имеет смысл, только если категория занимает больше 20% трат.",
 "Самая частая причина бросить таблицу по дням: вносить каждую покупку руками. В Кубыше траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами, а бюджет на день пересчитывается после каждой."]))
_t["sections"].insert(3, ("Таблица доходов и расходов на месяц для семьи", [
 "Формула та же: общие доходы минус общие обязательные платежи минус общие цели. Сначала договоритесь, какие расходы общие, а какие личные, и ведите один лист на семью, а личные траты каждый считает сам.",
 "Пример для дохода 220 000 ₽ на двоих: обязательные 110 000 ₽, цели 30 000 ₽, на жизнь 80 000 ₽, это около 2 650 ₽ в день на двоих при периоде 30 дней."]))
_t["faq"].append(("Как вести таблицу расходов по дням?", "Записывайте каждую трату с датой и категорией и раз в день сравнивайте сумму с бюджетом на день: деньги на жизнь, деленные на дни до зарплаты. В шаблоне выше это уже настроено."))
_k = PAGES["prilozhenie-kopilka"]
_k["title"] = "Приложение-копилка для iPhone: цели с суммой в месяц и датой, как поставить цель"
_k["modified"] = "2026-11-12"
_k["sections"].insert(1, ("Как поставить цель-копилку на iPhone", [
 "В Кубыше цель создается в разделе «Цели»: название, сумма и желаемая дата. Кубыш сразу посчитает, сколько откладывать в месяц, и покажет, успеваете ли вы при текущих тратах.",
 "Целей может быть несколько: подушка, отпуск, новый телефон. Они идут по приоритету, а накопления лежат на одном счете и распределяются между целями, как по конвертам.",
 "С каждой получки Кубыш советует, сколько отложить, а траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами, поэтому дата цели всегда честная."]))
_k["faq"].insert(0, ("Какое хорошее приложение-копилка на айфон?", "Ищите копилку, которая считает от зарплаты и показывает дату цели. Кубыш на iPhone держит несколько целей с суммой в месяц и датой, советует, сколько отложить с каждой получки, и подбирает вклады под сроки целей."))


# 12.11.2026 Вордстат: «как накопить на айфон» 2 629/мес (+ «быстро» 684) против «на телефон» 681; «как откладывать деньги с зарплаты» 566
_ph = PAGES["kak-nakopit-na-telefon"]
_ph["title"] = "Как накопить на айфон быстро: сколько откладывать и за сколько месяцев, без рассрочки"
_ph["h1"] = "Как накопить на айфон или новый телефон с зарплаты: план на 4–8 месяцев"
_ph["desc"] = "Как быстро накопить на айфон или новый телефон с зарплаты: сколько откладывать в месяц, за сколько месяцев выйдет, что выгоднее рассрочки. Калькулятор и примеры для дохода 150–220 тысяч."
_ph["sections"].insert(1, ("Как быстро накопить на айфон", [
 "Быстрее всего срок сокращают 3 вещи: продажа старого телефона (обычно минус 1–2 месяца), премия или кешбэк целиком в цель и одна крупная категория трат, урезанная на время накоплений, например доставка.",
 "Айфон за 120 000 ₽ при зарплате 180 000 ₽ и взносе 30 000 ₽ в месяц собирается за 4 месяца. Если сдать старый телефон за 30 000 ₽, хватит 3 месяцев.",
 "Не стоит урезать все сразу: план из десяти запретов ломается на третий день. Одна категория, сокращенная на треть, держится дольше и дает больше."]))
_ph["faq"].insert(0, ("Как быстро накопить на айфон?", "Откладывайте в день зарплаты 20–25% дохода на отдельный счет, продайте старый телефон и направьте в цель премию. При зарплате 180 000 ₽ айфон за 120 000 ₽ собирается за 3–4 месяца."))
_kk = PAGES["kak-kopit-dengi"]
_kk["modified"] = "2026-11-12"
_kk["sections"].insert(1, ("Как правильно откладывать деньги с зарплаты", [
 "Правильный порядок один: в день получки сначала обязательные платежи до следующей зарплаты, затем перевод на цели, и только остаток идет на жизнь. Если откладывать в конце месяца «что осталось», обычно не остается ничего.",
 "Сколько: ориентир 10–20% дохода. При зарплате 180 000 ₽ и обязательных расходах 95 000 ₽ комфортно 25 000–30 000 ₽ в месяц, это 300 000–360 000 ₽ за год.",
 "Куда: на отдельный накопительный счет, а не на карту для трат, чтобы деньги не смешивались с жизнью и приносили проценты.",
 "Если зарплата приходит дважды, откладывайте с каждой выплаты пропорционально: с аванса меньше, с зарплаты больше."]))
_kk["faq"].insert(0, ("Как правильно откладывать деньги с зарплаты?", "В день получки: сначала обязательные платежи, затем 10–20% на отдельный накопительный счет, остаток на жизнь до следующей зарплаты."))


# 12.11.2026 Google Search Console: показы с позиций 21–31 по этим запросам
_kp = PAGES["kuda-polozhit-dengi-pod-procent"]
_kp["modified"] = "2026-11-12"
_kp["sections"].insert(1, ("Накопительный счет с лестничным начислением процентов", [
 "Лестничное начисление значит, что ставка зависит от уровня: чем дольше деньги лежат без снятий или чем больше остаток, тем выше процент. В разных банках лестница устроена по-разному, поэтому всегда открывайте условия и смотрите, от чего именно растет ставка: от срока или от суммы.",
 "Лестница по сроку подходит для денег, которые точно не понадобятся несколько месяцев: отпуск через полгода, первоначальный взнос. Если снять раньше, ставка может откатиться к первой ступени.",
 "Лестница по сумме подходит для подушки безопасности: деньги доступны в любой момент, а процент выше на большом остатке. Сравнивайте итоговый доход за ваш срок, а не максимальную ставку в рекламе: до верхней ступени можно просто не дойти.",
 "Как выбрать: запишите сумму и срок цели и посчитайте доход в каждом варианте. Кубыш делает это сам: подбирает вклады и накопительные счета под сроки ваших целей, учитывает повышенные ставки для новых и зарплатных клиентов и показывает доход в месяц, а открываете счет вы на сайте банка."]))
_kp["faq"].insert(0, ("Что такое накопительный счет с лестничным начислением процентов?", "Это счет, где ставка растет ступенями: с каждым периодом хранения без снятий или с ростом остатка. Перед открытием проверьте, от чего зависит ставка и что будет при снятии."))
_bm = PAGES["byudzhet-na-mesyats"]
_bm["modified"] = "2026-11-12"
for _i,(_h,_p) in enumerate(_bm["sections"]):
    if _h.startswith("Бюджет на месяц для семьи"):
        _bm["sections"][_i] = ("Как составить бюджет семьи на месяц", [
         "Формула та же, что и для личного бюджета, но сначала договоренность: какие расходы общие, а какие личные. Общие обычно жилье, коммунальные платежи, продукты, дети, общие цели.",
         "Шаги: 1) сложите доходы обоих за период с датами выплат; 2) вычтите общие обязательные платежи; 3) отложите на общие цели, например подушку на 3–6 месяцев общих расходов; 4) остаток разделите на общие траты на жизнь и личные суммы каждого.",
         "Пример: доходы 160 000 ₽ и 110 000 ₽, всего 270 000 ₽. Общие обязательные 140 000 ₽, общие цели 40 000 ₽. Остается 90 000 ₽: например, 50 000 ₽ на общие продукты и быт и по 20 000 ₽ личных денег каждому, которые никто не обсуждает.",
         "Личные суммы снимают половину семейных споров о деньгах: каждый тратит свое без отчета. Кубыш рассчитан на личный бюджет, поэтому для семьи удобно, когда каждый ведет свою часть в своем приложении, а общие цели и платежи согласованы заранее."])
_bm["faq"].append(("Как составить бюджет семьи на месяц?", "Сложите доходы обоих, вычтите общие обязательные платежи и взносы на общие цели, остаток разделите на общие траты и личные суммы каждого."))

# 20.11.2026 Вебмастер: показы есть, кликов нет. «копилка приложение ios» 4,6, «приложение для накопления
# денег на цель» 6,3, «…apple» 3,7; таблица: хвосты «скачать», «шаблон», «на месяц» 5–12. Title и description
# под эти формулировки + досрочное погашение кредитов из 1.8.1 (формулировки ASO_V1.8.1 в маркетосе).
_DEBT_POINT = "Помогает закрыть кредит раньше: сколько вносить досрочно, новая дата закрытия и сколько меньше переплатите"
_k["title"] = "Копилка на iPhone: приложение для накопления денег на цель"
_k["desc"] = ("Копилка для iOS: несколько целей, сумма в месяц и дата для каждой, план от зарплаты. "
              "Кубыш помогает и закрыть кредит раньше: покажет новую дату закрытия и сколько меньше переплатите.")
_k["modified"] = "2026-11-20"
_k["app"]["points"].insert(3, _DEBT_POINT)
_t["title"] = "Таблица доходов и расходов на месяц: шаблон Excel скачать бесплатно"
_t["desc"] = ("Готовый шаблон Excel и Google Таблиц бесплатно: доходы, обязательные платежи, траты по дням и бюджет на день. "
              "Если есть кредит, Кубыш подскажет, как закрыть его раньше.")
_t["modified"] = "2026-11-20"
_t["app"]["points"].insert(3, _DEBT_POINT)

MERGED = {'planirovanie-byudzheta': 'byudzhet-na-mesyats', 'planirovshchik-byudzheta': 'byudzhet-na-mesyats', 'kontrol-finansov': 'byudzhet-na-mesyats', 'finansovye-celi': 'kak-kopit-dengi', 'kak-nakopit-na-otpusk': 'kak-kopit-dengi', 'kak-nakopit-na-svadbu': 'kak-kopit-dengi', 'kalkulyator-finansovoy-podushki': 'finansovaya-podushka', 'kalkulyator-nakopleniy': 'prilozhenie-kopilka', 'analiz-rashodov': 'kuda-uhodyat-dengi', 'kak-ekonomit-dengi': 'kuda-uhodyat-dengi'}
for _old in MERGED:
    PAGES.pop(_old, None)
for _cfg in PAGES.values():
    _cfg['related'] = list(dict.fromkeys(MERGED.get(r, r) for r in _cfg.get('related', [])))


# --- 26.11.2026: страницы под боль (Алиса берет kubysh.com там, где мы в органике 1-2) ---
PAGES["kak-perestat-zhit-ot-zarplaty-do-zarplaty"] = {
 "published":"2026-11-26", "modified":"2026-11-26",
 "title":"Как перестать жить от зарплаты до зарплаты и тратить все",
 "desc":"Почему уходит вся зарплата даже при хорошем доходе и как выйти из круга за 3 получки: порядок денег в день зарплаты, бюджет на день, первый резерв и пример на 180 000 ₽.",
 "h1":"Как перестать жить от зарплаты до зарплаты и тратить всю зарплату",
 "lead":"Жить от зарплаты до зарплаты можно и с доходом 80 тысяч, и с доходом 250. Дело почти никогда не в сумме. Дело в порядке: если деньги сначала тратятся, а откладывается то, что осталось, к получке не остается ничего при любой зарплате. Ниже разбор, почему так происходит, и план, который выводит из круга за 3 получки.",
 "answer":"В день каждой получки сначала отложите обязательные платежи до следующей получки и небольшую сумму в резерв, а остаток разделите на дни до следующего дохода. Это ваш бюджет на день. Через 2–3 получки появится запас, и последняя неделя перестанет быть нервной.",
 "tool":"budget",
 "app":{"title":"Кубыш раскладывает каждую получку за вас","img":"insight-1-7.webp","alt":"Инсайт дня в Кубыше: бюджет на сегодня и запас в днях до получки",
        "points":["С каждой получки сам раскладывает деньги на платежи, подушку и цели","Показывает, сколько оптимально потратить сегодня","Запас в днях: видно, хватит ли до следующей получки","Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами"]},
 "sections":[
  ("Почему живут от зарплаты до зарплаты даже с хорошим доходом",[
   "Расходы растут вместе с доходом. Новая зарплата быстро превращается в новую аренду, кредит на машину, привычку к доставке. Через полгода прибавка уже распределена, а ощущение «денег впритык» остается прежним.",
   "Деньги на карте выглядят как деньги на жизнь. Когда приходит зарплата, на карте лежит вся сумма, и мозг воспринимает ее как доступную. Хотя часть уже принадлежит аренде, кредиту и коммунальным платежам.",
   "Бюджет считают по календарю, а живут по получкам. Месяц начинается 1-го, а деньги приходят 10-го и 25-го. В итоге первая неделя после зарплаты кажется богатой, а последняя бедной, хотя денег за период было достаточно.",
   "Откладывают то, что осталось. Это главная причина. Если копить в конце периода, копить нечего: деньги занимают все свободное место, как газ в сосуде."]),
  ("Признаки, что вы в этом круге",[
   "<ul><li>За 3–5 дней до зарплаты вы считаете деньги и откладываете покупки.</li><li>Неожиданная трата в 10–15 тысяч сразу ломает весь месяц.</li><li>Накопления появляются после премии и исчезают за пару месяцев.</li><li>Вы не можете сказать, сколько денег свободно прямо сейчас, без похода в банковское приложение.</li><li>Кредитка или займ закрывают последнюю неделю, а потом гасятся из следующей зарплаты.</li></ul>",
   "Если узнали себя хотя бы в двух пунктах, дело не в дисциплине. Просто у денег нет порядка, и он восстанавливается за несколько получек."]),
  ("Пример: 180 000 ₽ в месяц и ноль к получке",[
   "Аванс 70 000 ₽ приходит 10-го, зарплата 110 000 ₽ приходит 25-го. Обязательные платежи (аренда, кредит, связь, подписки, проезд) 95 000 ₽ в месяц. Откладывать человек собирается «что останется».",
   '<table class="data"><tr><th>Строка</th><th>Сумма</th></tr><tr><td>Доход за месяц</td><td>180 000 ₽</td></tr><tr><td>Обязательные платежи</td><td>95 000 ₽</td></tr><tr><td>Свободно на жизнь</td><td>85 000 ₽</td></tr><tr><td>Доставка и кафе «по чуть-чуть»</td><td>27 000 ₽</td></tr><tr><td>Такси и мелкие покупки</td><td>19 000 ₽</td></tr><tr class="total"><td>Осталось к получке</td><td>0 ₽</td></tr></table>',
   "Те же деньги в другом порядке: в день каждой получки 15 000 ₽ уходят в резерв и на цели, остаток делится на дни. На жизнь остается 55 000 ₽, это около 1 800 ₽ в день. Ограничений почти не чувствуется, а за год собирается 360 000 ₽, подушка на 3–4 месяца обязательных расходов."]),
  ("Шаги: как выйти из круга за 3 получки",[
   "<ol><li><strong>Получка 1.</strong> Выпишите все обязательные платежи с датами и в день зарплаты сразу отделите сумму на них до следующей получки. Остаток разделите на дни.</li><li><strong>Получка 2.</strong> Переведите в резерв 3–5% дохода в день зарплаты, до любых трат. Даже 5 000 ₽ меняют последнюю неделю.</li><li><strong>Получка 3.</strong> Посмотрите, на что ушло больше всего, и выберите одну категорию, которую будете держать в рамках. Одну, а не все сразу.</li><li>Когда резерв дорастет до одного месяца обязательных расходов, увеличьте отчисления и добавьте первую цель с датой.</li></ol>",
   "Аванс и зарплату считайте отдельными периодами. У каждого свои платежи и свой бюджет на день, иначе первая половина месяца съедает вторую."]),
  ("Как перестать тратить всю зарплату",[
   "Сначала себе, потом всем остальным. Резерв и цели откладываются в день получки автоматическим переводом на отдельный накопительный счет. То, что не лежит на карте для трат, не тратится случайно.",
   "Одна цифра на день вместо десяти категорий. Бюджет на день (деньги на жизнь, деленные на дни до получки) проще держать в голове, чем лимиты на каждую категорию. Потратили больше сегодня, завтра сумма чуть меньше, и это видно сразу.",
   "Крупные траты планируются, а не случаются. Подарки, отпуск, ремонт техники знаете заранее. Если раскладывать их на несколько получек, они перестают пробивать бюджет.",
   "Без запретов. Жесткая экономия держится 2–3 недели, потом случается срыв, и все тратится с удвоенной силой. Работает другое: заранее знать, сколько можно позволить себе спокойно, и тратить эту сумму без чувства вины."]),
  ("Есть ли приложение, чтобы не тратить всю зарплату",[
   "Обычный трекер расходов показывает прошлое: куда ушли деньги. Чтобы выйти из круга, нужно другое: приложение, которое в день получки раскладывает деньги наперед и каждый день подсказывает, сколько оптимально потратить, чтобы хватило до следующей зарплаты.",
   "Кубыш сделан под эту задачу. Вы указываете даты аванса и зарплаты, обязательные платежи и цели. С каждой получки он сам раскладывает деньги на платежи, подушку и цели, а остаток превращает в бюджет на день. Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами, остальные можно внести скриншотом.",
   "Если приложение не подходит, начните с таблицы: <a href=\"/tablica-dohodov-i-rashodov/\">шаблон доходов и расходов от получки до получки</a> решает ту же задачу вручную."]),
  ("Когда дело действительно в доходе",[
   "Если после всех шагов бюджет на день меньше, чем нужно на еду и проезд, проблема в соотношении дохода и обязательных платежей. Когда они забирают больше 60–70% дохода, порядок денег поможет только частично.",
   "Тогда стоит пересмотреть крупные статьи: рефинансировать кредит под меньшую ставку, закрыть самый дорогой долг досрочно, пересобрать подписки и тарифы. Если денег не хватает прямо сейчас, начните с плана на ближайшие дни: <a href=\"/ne-hvataet-deneg-do-zarplaty/\">что делать, если не хватает денег до зарплаты</a>."])],
 "faq":[
  ("Как перестать жить от зарплаты до зарплаты?","Поменяйте порядок денег: в день получки сначала отложите обязательные платежи до следующей зарплаты и 3–5% в резерв, остаток разделите на дни. Через 2–3 получки появится запас, и последняя неделя перестанет быть нервной."),
  ("Почему я трачу всю зарплату?","Чаще всего потому, что откладываете то, что осталось, а деньги на карте выглядят как доступные. Расходы растут вместе с доходом, поэтому прибавка не помогает. Помогает правило «сначала себе» и бюджет на день."),
  ("Сколько откладывать, чтобы выйти из круга?","Для начала 3–5% дохода в день каждой получки. При зарплате 150 000 ₽ это 4 500–7 500 ₽. Цель первых месяцев: резерв на один месяц обязательных расходов, потом подушка на 3–6 месяцев."),
  ("Есть ли приложение, чтобы не тратить всю зарплату?","Да. Кубыш для iPhone раскладывает каждую получку на платежи, подушку и цели и каждый день показывает, сколько оптимально потратить, чтобы хватило до следующей зарплаты. Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами."),
  ("Поможет ли повышение зарплаты?","Само по себе редко. Без порядка новая сумма за несколько месяцев распределяется по новым тратам. Если повышение уже случилось, сразу направьте его половину в резерв и цели, пока расходы не подросли.")],
 "related":["ne-hvataet-deneg-do-zarplaty","skolko-mozhno-tratit","finansovaya-podushka"]}

PAGES["ne-mogu-nakopit-dengi"] = {
 "published":"2026-11-26", "modified":"2026-11-26",
 "title":"Не могу накопить деньги: 7 причин и что делать с каждой",
 "desc":"Почему не получается накопить деньги с зарплаты: 7 причин, короткий тест, пример на 150 000 ₽ и что делать, если накопления все время приходится тратить.",
 "h1":"Не могу накопить деньги: почему не получается и что с этим делать",
 "lead":"Если накопить не получается, это почти никогда не про силу воли. Обычно мешает одна из семи причин, и у каждой свое решение. Ниже короткий тест, чтобы найти свою, пример на зарплату 150 000 ₽ и план, который выдерживает обычную жизнь.",
 "answer":"Чаще всего накопить не получается, потому что откладывают в конце месяца, хранят накопления на карте для трат и копят без даты. Откладывайте в день получки на отдельный счет, сначала соберите резерв на месяц расходов и дайте каждой цели сумму и дату.",
 "tool":"savings",
 "app":{"title":"Кубыш показывает, когда вы накопите","img":"insight-1-7.webp","alt":"Кубыш: цели с суммой в месяц и датой, план от получки",
        "points":["С каждой получки советует, сколько отложить","У каждой цели сумма в месяц и дата","Подушка всегда первая цель","Бюджет на день, чтобы копить без срывов"]},
 "sections":[
  ("7 причин, почему не получается накопить",[
   "<ol><li><strong>Откладываете то, что осталось.</strong> В конце периода не остается ничего, даже при хорошем доходе.</li><li><strong>Накопления лежат на карте для трат.</strong> Их не видно отдельно, и они незаметно растворяются в покупках.</li><li><strong>Нет резерва.</strong> Любая неожиданность, ремонт или лечение, забирает накопленное на цель.</li><li><strong>Цель без даты.</strong> «Накопить на отпуск» не мотивирует. «120 000 ₽ к июлю» мотивирует.</li><li><strong>Слишком жесткий план.</strong> Отложить 30% и ни рубля на радости держится месяц, потом срыв.</li><li><strong>Долги с высокой ставкой.</strong> Пока кредитка стоит 30% годовых, копить под 15% невыгодно.</li><li><strong>Не видно, сколько можно тратить.</strong> Без бюджета на день траты съедают и то, что было отложено мысленно.</li></ol>"]),
  ("Короткий тест: какая причина ваша",[
   "<ul><li>Деньги на цель лежат на той же карте, что и на жизнь? Причина 2.</li><li>Последние накопления ушли на неожиданную трату? Причина 3, начните с резерва.</li><li>Вы откладываете в конце месяца или «когда получится»? Причина 1.</li><li>Можете назвать дату, к которой накопите? Если нет, причина 4.</li><li>Бросали накопления после месяца строгой экономии? Причина 5.</li><li>Есть кредитка или займ, который переходит из месяца в месяц? Причина 6.</li></ul>",
   "Обычно совпадают две-три причины. Начните с той, что в списке выше: порядок денег решает больше, чем экономия."]),
  ("Пример: зарплата 150 000 ₽",[
   "Аванс 60 000 ₽ и зарплата 90 000 ₽. Обязательные платежи 80 000 ₽. Раньше человек откладывал в конце месяца, и за полгода накопилось 12 000 ₽, которые ушли на ремонт телефона.",
   '<table class="data"><tr><th>В день каждой получки</th><th>Сумма в месяц</th></tr><tr><td>Резерв на непредвиденное</td><td>7 500 ₽</td></tr><tr><td>Цель: отпуск к июлю</td><td>12 500 ₽</td></tr><tr><td>Деньги на жизнь</td><td>50 000 ₽</td></tr><tr class="total"><td>Бюджет на день</td><td>~1 650 ₽</td></tr></table>',
   "За 8 месяцев собирается 60 000 ₽ резерва и 100 000 ₽ на отпуск. Если случится ремонт телефона, он оплачивается из резерва, а отпуск остается на месте. Это и есть разница между «не могу накопить» и спокойными накоплениями."]),
  ("Что делать с каждой причиной",[
   "Откладывать в день получки. Настройте автоматический перевод на накопительный счет на дату зарплаты. Не надо помнить и решать каждый раз.",
   "Держать накопления отдельно. Отдельный накопительный счет для резерва и по возможности отдельная копилка на каждую цель.",
   "Сначала резерв. Первая цель: один месяц обязательных расходов. Потом подушка на 3–6 месяцев, и только потом остальные цели. Так цели перестают конфликтовать с жизнью.",
   "Дать цели сумму и дату. Сумма в месяц считается просто: остаток до цели, деленный на число месяцев. Калькулятор выше считает это за вас.",
   "Оставить место для радости. План, в котором есть деньги на кафе и подарки, живет годами. План из одних запретов живет месяц.",
   "Сначала дорогие долги. Если ставка по долгу выше ставки по накопительному счету, досрочное погашение выгоднее накоплений."]),
  ("Если накопления все время приходится тратить",[
   "Это признак того, что копите на цели без резерва. Любой непредвиденный расход берется из накоплений, и кажется, что копить бесполезно. На самом деле накопления сработали как подушка, просто ее никто так не назвал.",
   "Разделите деньги на две части: резерв на непредвиденное и цели. Резерв можно тратить без чувства вины, для этого он и нужен. Главное, восстановить его с ближайших получек. Подробно о размере резерва: <a href=\"/finansovaya-podushka/\">финансовая подушка безопасности</a>."]),
  ("Как не сорваться через месяц",[
   "Начните с небольшой суммы, 5–10% дохода, и увеличивайте ее, когда привыкнете. Лучше 7 000 ₽ каждый месяц, чем 30 000 ₽ один раз.",
   "Смотрите на дату, а не на процент. «Отпуск в июле» мотивирует сильнее, чем «накоплено 40%».",
   "Если пропустили месяц, не начинайте заново. План просто сдвигается, и это нормально. Подробнее о спокойном подходе: <a href=\"/kak-nakopit-bez-stressa/\">как накопить деньги без стресса</a>."]),
  ("Как помогает Кубыш",[
   "Кубыш строит план от получки до получки. С каждой зарплаты советует, сколько отложить на подушку и цели, показывает дату, когда вы накопите, и бюджет на день, чтобы отложенное не уходило на текущие траты. Подушка в нем всегда первая цель.",
   "Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами, поэтому план совпадает с тем, что на карте. Деньги остаются в банке: Кубыш их не переводит и ничего не списывает."])],
 "faq":[
  ("Почему не получается накопить деньги?","Чаще всего потому, что откладывают в конце месяца, хранят накопления на карте для трат, копят без резерва и без даты. Порядок денег в день получки решает больше, чем экономия."),
  ("Как начать копить, если не получается?","В день ближайшей зарплаты переведите 5–10% дохода на отдельный накопительный счет. Первая цель: резерв на один месяц обязательных расходов. Потом подушка на 3–6 месяцев и цели с датами."),
  ("Что делать, если накопления все время уходят?","Разделите их на резерв и цели. Резерв тратится на непредвиденное без чувства вины и восстанавливается с ближайших получек, а деньги на цели не трогаются."),
  ("Сколько откладывать с зарплаты?","Для начала 5–10% дохода, потом 10–20%. При зарплате 150 000 ₽ это 7 500–15 000 ₽ в месяц на старте."),
  ("Какое приложение помогает копить?","Кубыш для iPhone: с каждой получки советует, сколько отложить, показывает дату накопления по каждой цели и бюджет на день. Траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка подтягиваются сами.")],
 "related":["kak-kopit-dengi","finansovaya-podushka","kak-nakopit-bez-stressa"]}

# Перелинковка на страницы под боль
def _link(slug, prefix, html_p):
    PAGES[slug]["sections"] = [(h, ps + [html_p] if h.startswith(prefix) else ps) for h, ps in PAGES[slug]["sections"]]
_link("kak-kopit-dengi", "Почему не получается копить", '<p>Разбор 7 причин и короткий тест: <a href="/ne-mogu-nakopit-dengi/">не могу накопить деньги, что делать</a>.</p>')
_link("ne-hvataet-deneg-do-zarplaty", "Шаги: как выйти из круга", '<p>Как перестать тратить всю зарплату и выйти из режима «от зарплаты до зарплаты»: <a href="/kak-perestat-zhit-ot-zarplaty-do-zarplaty/">пошаговый план на 3 получки</a>.</p>')

# Дожим до топ-3: заголовки и разделы под запросы с показами (Вебмастер 20.11, Search Console 28.10–24.11)
PAGES["kak-raspredelit-zarplatu"]["title"] = "Как распределить зарплату и аванс: пример, таблица, калькулятор"
PAGES["kak-raspredelit-zarplatu"]["desc"] = "Таблица распределения зарплаты на месяц: что оплатить первым, сколько отложить и какой бюджет на день останется. Калькулятор и пример с авансом и зарплатой."
PAGES["kak-raspredelit-zarplatu"]["modified"] = "2026-11-26"
PAGES["kak-nakopit-bez-stressa"]["title"] = "Как накопить деньги без стресса: план и примеры с зарплаты"
PAGES["kak-nakopit-bez-stressa"]["desc"] = "Как копить деньги без стресса, с примерами на зарплату 60, 80 и 120 тысяч: сколько откладывать, с чего начать подушку и что делать, если сорвались."
PAGES["kak-nakopit-bez-stressa"]["modified"] = "2026-11-26"
PAGES["prilozhenie-kopilka"]["sections"].insert(1, ("Какое приложение-копилку выбрать на iPhone (iOS)", [
 "Хорошее приложение-копилка на айфон отвечает не на вопрос «сколько накоплено», а на вопрос «когда я накоплю». Для этого у каждой цели должны быть сумма, дата и взнос в месяц, а сама копилка должна знать, когда у вас зарплата.",
 "<ul><li><strong>Несколько целей сразу</strong> с отдельной датой для каждой: подушка, отпуск, телефон.</li><li><strong>План от зарплаты</strong>, а не от календарного месяца: взнос откладывается в день получки.</li><li><strong>Связь с бюджетом</strong>: копилка видит траты и предупреждает, если цель уезжает.</li><li><strong>Данные из банка</strong> без ручного ввода каждой траты.</li><li><strong>Деньги остаются в банке</strong>: приложение планирует, а не хранит и не переводит.</li></ul>",
 "Кубыш для iPhone закрывает все пять пунктов: цели с датами, план от получки, бюджет на день и траты из Сбера, Т-Банка, Яндекс Банка, Альфа-Банка и Озон Банка."]))
PAGES["prilozhenie-kopilka"]["modified"] = "2026-11-26"
PAGES["tablica-dohodov-i-rashodov"]["sections"].insert(3, ("Таблица доходов и расходов для одного человека", [
 "Для одного человека таблица проще, чем для семьи: один доход (или аванс и зарплата), свои обязательные платежи и свои цели. Достаточно пяти блоков: доходы с датами, обязательные платежи, цели, деньги на жизнь и бюджет на день.",
 "Главное отличие от семейной таблицы: не нужно делить общие расходы. Зато важнее резерв. Если доход один, подушка на 6 месяцев обязательных расходов надежнее, чем на 3."]))
PAGES["tablica-dohodov-i-rashodov"]["modified"] = "2026-11-26"


# Январь 2027: таблицы, трекеры, калькуляторы под запросы, где нужен готовый инструмент
from seo_pages_202701 import CALC_ASSETS, LLMS_BLOCK, PAGES_202701
from seo_pages_autorecord import AUTORECORD_PAGES, LLMS_AUTORECORD
from seo_pages_20261229 import LLMS_COMPARE, PAGES_20261229, strengthen
PAGES.update(PAGES_202701)
PAGES.update(AUTORECORD_PAGES)
PAGES.update(PAGES_20261229)
PAGES["prilozhenie-dlya-kontrolya-rashodov"]["related"] = ["uchet-rashodov-iz-sms-i-pushey"] + PAGES["prilozhenie-dlya-kontrolya-rashodov"].get("related", [])[:3]
for _slug in ("prilozhenie-kopilka", "tablica-dohodov-i-rashodov", "kak-nakopit-bez-stressa", "prilozhenie-dlya-kontrolya-rashodov"):
    PAGES[_slug]["modified"] = "2026-12-28"
RELEASE_NAMES = {c["slug"]: c["title"] for c in json.loads((Path(__file__).parent / "seo_release_20261124.json").read_text(encoding="utf-8"))["cards"]}
_link("kuda-polozhit-dengi-pod-procent", "Безопасность", '<p>С 1 января 2027 года для вкладов в рублях на срок больше трех лет действует отдельный лимит страхования 2 млн ₽. Для обычных вкладов и накопительных счетов лимит прежний: 1,4 млн ₽ на человека в одном банке.</p>')
PAGES["kuda-polozhit-dengi-pod-procent"]["sources"] = PAGES["kuda-polozhit-dengi-pod-procent"].get("sources", []) + [("Российская газета: что изменится для вкладчиков в 2027 году, интервью с главой АСВ", "https://rg.ru/2026/12/22/schet-na-milliony.html")]
PAGES["kuda-polozhit-dengi-pod-procent"]["modified"] = "2026-12-27"

strengthen(PAGES)

# Smart App Banner: человек с iPhone из поиска видит установку сразу, без прокрутки до кнопки
APP_BANNER = '<meta name="apple-itunes-app" content="app-id=6778792103, app-argument=https://apps.apple.com/app/id6778792103">'


def app_html(app: dict | None) -> str:
    if not app:
        return ""
    points = "".join(f"<li>{html.escape(x)}</li>" for x in app["points"])
    return (f'<section class="app" aria-label="Кубыш"><img src="/img/{app["img"]}" width="852" height="1791" alt="{html.escape(app["alt"])}" loading="lazy" decoding="async">'
            f'<div><h2>{html.escape(app["title"])}</h2><ul>{points}</ul><a class="btn js-appstore" href="/go/appstore?from=seo">Скачать в App Store</a>'
            f'<p class="note">Первый период до получки бесплатно. Сбер, Т-Банк, Яндекс Банк, Альфа-Банк и Озон Банк подключаются напрямую, другие банки через пуши и СМС</p></div></section>')


def tool_html(kind: str | None) -> str:
    if kind == "budget":
        return '<section class="tool" aria-label="Калькулятор бюджета на день"><h2>Посчитать бюджет на день</h2><label for="b-income">Доход за период (аванс + зарплата), ₽</label><input id="b-income" inputmode="numeric" value="80000"><label for="b-mandatory">Обязательные платежи, ₽</label><input id="b-mandatory" inputmode="numeric" value="35000"><label for="b-goals">Отложить на цели, ₽</label><input id="b-goals" inputmode="numeric" value="15000"><label for="b-days">Дней до следующей получки</label><input id="b-days" inputmode="numeric" value="30"><output id="budget-output" aria-live="polite"></output></section>'
    if kind == "rule":
        return '<section class="tool" aria-label="Калькулятор правила 50/30/20"><h2>Посчитать 50/30/20</h2><label for="r-income">Доход за месяц после налога, ₽</label><input id="r-income" inputmode="numeric" value="80000"><output id="rule-output" aria-live="polite"></output></section>'
    if kind == "budget-template":
        return ('<section class="download" aria-label="Скачать шаблон"><h2>Скачать таблицу доходов и расходов</h2>'
                '<p>Excel-файл на период от получки до получки: доходы, обязательные платежи, цели, бюджет на день и траты по категориям. Формулы уже настроены, пример заполнен.</p>'
                '<a class="btn js-download" href="/files/tablica-dohodov-i-rashodov-kubysh.xlsx" download>Скачать Excel (.xlsx)</a>'
                '<p class="note">Для Google Таблиц: sheets.google.com → Файл → Импорт → Загрузка. Открывается и в Numbers на Mac и iPhone.</p></section>')
    if kind == "savings":
        return '''<section class="tool" aria-label="Калькулятор накоплений"><h2>Посчитать взнос</h2><label for="target">Цель, ₽</label><input id="target" inputmode="numeric" value="500000"><label for="start">Уже накоплено, ₽</label><input id="start" inputmode="numeric" value="50000"><label for="months">Срок, месяцев</label><input id="months" inputmode="numeric" value="18"><output id="savings-output"></output><p class="note">Без учёта процентов, инфляции и инвестиционной доходности.</p></section>'''
    if kind == "deposit":
        return '''<section class="tool" aria-label="Калькулятор дохода по вкладу"><h2>Посчитать доход с накоплений</h2><label for="d-sum">Сумма, ₽</label><input id="d-sum" inputmode="numeric" value="300000"><label for="d-rate">Ставка, % годовых</label><input id="d-rate" inputmode="decimal" value="14"><label for="d-months">Срок, месяцев</label><input id="d-months" inputmode="numeric" value="6"><output id="deposit-output" aria-live="polite"></output><p class="note">Простые проценты без капитализации и налога. Ставку берите с сайта банка, она меняется.</p></section>'''
    if kind == "cushion":
        return '''<section class="tool" aria-label="Калькулятор финансовой подушки"><h2>Посчитать резерв</h2><label for="essential">Обязательные расходы в месяц, ₽</label><input id="essential" inputmode="numeric" value="60000"><label for="cushion-months">Сколько месяцев покрыть</label><input id="cushion-months" inputmode="numeric" value="3"><output id="cushion-output"></output><p class="note">Это ориентир по введённым расходам, а не индивидуальная финансовая рекомендация.</p></section>'''
    return ""


def page(slug: str, cfg: dict) -> str:
    canonical = f"https://kubysh.com/{slug}/"
    related = []
    for rel in cfg.get("related", []):
        if rel in PAGES:
            name = PAGES[rel]["h1"]
        elif rel == "finansovaya-podushka": name = "Финансовая подушка безопасности"
        elif rel == "skolko-mozhno-tratit": name = "Сколько можно тратить до зарплаты"
        elif rel in RELEASE_NAMES: name = RELEASE_NAMES[rel]
        else: name = rel.replace('-', ' ').capitalize()
        related.append(f'<a class="card" href="/{rel}/"><strong>{html.escape(name)}</strong><span>Продолжить по теме →</span></a>')
    sections = []
    for heading, paras in cfg["sections"]:
        sections.append(f"<h2>{html.escape(heading)}</h2>")
        if heading.lower().startswith("простая система") or heading.lower().startswith("шаг"):
            sections.append("<ol class=\"steps\">"+"".join(f"<li>{html.escape(p)}</li>" for p in paras)+"</ol>")
        else:
            sections.extend(p if p.startswith("<") else f"<p>{html.escape(p)}</p>" for p in paras)
    faq_html = "".join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q,a in cfg["faq"])
    faq_schema = [{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in cfg["faq"]]
    schema = {"@context":"https://schema.org","@graph":[
        {"@type":"Organization","@id":"https://kubysh.com/#org","name":SITE_NAME,"url":SITE_URL,"sameAs":["https://apps.apple.com/app/id6778792103"],"logo":{"@type":"ImageObject","url":"https://kubysh.com/icon-192.png","width":192,"height":192}},
        {"@type":"WebSite","@id":"https://kubysh.com/#website","url":SITE_URL,"name":"Кубыш — финансовый навигатор","inLanguage":"ru-RU","publisher":{"@id":"https://kubysh.com/#org"}},
        {"@type":"BreadcrumbList","@id":f"{canonical}#breadcrumbs","itemListElement":[{"@type":"ListItem","position":1,"name":"Кубыш","item":SITE_URL},{"@type":"ListItem","position":2,"name":"Личные финансы","item":"https://kubysh.com/lichnye-finansy/"},{"@type":"ListItem","position":3,"name":cfg["h1"],"item":canonical}]},
        {"@type":"Article","@id":f"{canonical}#article","headline":cfg["h1"],"description":cfg["desc"],"image":SOCIAL_IMAGE,"inLanguage":"ru-RU","datePublished":cfg.get("published",PUBLISHED_DATE),"dateModified":cfg.get("modified",MODIFIED_DATE),"author":{"@type":"Person","name":"Кирилл Попов","url":"https://kubysh.com/o-proekte/","image":"https://kubysh.com/img/kirill-popov.jpg","jobTitle":"Создатель приложения Кубыш"},"publisher":{"@id":"https://kubysh.com/#org"},"isPartOf":{"@id":"https://kubysh.com/#website"},"mainEntityOfPage":canonical,"citation":[url for _,url in SOURCES+cfg.get("sources",[])]},
        {"@type":"FAQPage","@id":f"{canonical}#faq","mainEntity":faq_schema}
    ]}
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(cfg['title'])}</title><meta name="description" content="{html.escape(cfg['desc'])}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="canonical" href="{canonical}"><meta property="og:type" content="article"><meta property="og:locale" content="ru_RU"><meta property="og:site_name" content="Кубыш"><meta property="og:url" content="{canonical}"><meta property="og:title" content="{html.escape(cfg['title'])}"><meta property="og:description" content="{html.escape(cfg['desc'])}"><meta property="og:image" content="{SOCIAL_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Кубыш — финансовый навигатор до получки"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(cfg['title'])}"><meta name="twitter:description" content="{html.escape(cfg['desc'])}"><meta name="twitter:image" content="{SOCIAL_IMAGE}"><link rel="stylesheet" href="/assets/seo.css?v={SEO_ASSET_VERSION}"><script defer src="/assets/seo.js?v={SEO_JS_VERSION}"></script>{cfg.get('assets','')}<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head><body><header><div class="wrap top"><a class="logo" href="/">Кубы<span>ш</span></a><nav class="topnav"><a class="hub" href="/lichnye-finansy/">Личные финансы</a><a class="install js-appstore" href="/go/appstore?from=seo">Установить</a></nav></div></header><main class="wrap"><nav class="crumbs"><a href="/">Кубыш</a> → <a href="/lichnye-finansy/">Личные финансы</a> → {html.escape(cfg['h1'])}</nav><h1>{html.escape(cfg['h1'])}</h1><p class="byline">Автор: <a href="/o-proekte/">Кирилл Попов</a>, создатель Кубыша · обновлено {cfg.get('modified',MODIFIED_DATE)}</p><p class="lead">{html.escape(cfg['lead'])}</p><div class="answer"><strong>Коротко:</strong> {html.escape(cfg['answer'])}</div>{cfg['calc'] + app_html(cfg.get('app')) if cfg.get('calc') else app_html(cfg.get('app')) + tool_html(cfg.get('tool'))}{''.join(sections)}<section class="faq"><h2>Частые вопросы</h2>{faq_html}</section><section class="related"><h2>Что читать дальше</h2><div class="grid">{''.join(related)}</div></section><section><h2>Источники и методика</h2><p>Материал подготовлен редакцией Кубыша как образовательный. Мы отделяем общую арифметику бюджета от индивидуальных финансовых решений и не подменяем персональную консультацию.</p><ul class="sources">{''.join(f'<li><a href="{u}" rel="noopener">{html.escape(n)}</a></li>' for n,u in SOURCES+cfg.get('sources',[]))}<li><a href="/metodologiya/">Как мы готовим материалы и расчёты</a></li></ul></section><div class="cta"><h2>Пусть план пересчитывается сам</h2><p>Кубыш показывает, сколько оптимально потратить сегодня до следующего дохода с учётом обязательных платежей и целей.</p><a class="btn js-appstore" href="/go/appstore?from=seo">Открыть в App Store</a></div><p class="updated">Обновлено {cfg.get('modified',MODIFIED_DATE)}. Не является индивидуальной финансовой рекомендацией.</p></main><footer><div class="wrap"><div class="links"><a href="/lichnye-finansy/">Все гайды</a><a href="/o-proekte/">О проекте</a><a href="/metodologiya/">Методология</a><a href="/privacy/">Политика ПД</a><a href="/terms/">Соглашение</a></div>© Кубыш</div></footer></body></html>'''


def hub() -> str:
    cards = "".join(f'<a class="card" href="/{s}/"><strong>{html.escape(c["h1"])}</strong><span>{html.escape(c["desc"])}</span></a>' for s,c in PAGES.items())
    canonical = "https://kubysh.com/lichnye-finansy/"
    title = "Материалы Кубыша: личные финансы, история и методология"
    desc = "История Кубыша и Кирилла Попова, методология расчётов, гайды и калькуляторы по бюджету, расходам, накоплениям, подушке и финансовым целям."
    schema={"@context":"https://schema.org","@graph":[
        {"@type":"Organization","@id":"https://kubysh.com/#org","name":SITE_NAME,"url":SITE_URL,"sameAs":["https://apps.apple.com/app/id6778792103"]},
        {"@type":"WebSite","@id":"https://kubysh.com/#website","url":SITE_URL,"name":"Кубыш — финансовый навигатор","inLanguage":"ru-RU","publisher":{"@id":"https://kubysh.com/#org"}},
        {"@type":"CollectionPage","@id":f"{canonical}#page","name":"Материалы Кубыша","url":canonical,"description":desc,"inLanguage":"ru-RU","dateModified":HUB_MODIFIED_DATE,"isPartOf":{"@id":"https://kubysh.com/#website"},"about":["Кубыш","Кирилл Попов","личные финансы","бюджет","расходы","накопления"],"hasPart":[{"@id":"https://kubysh.com/o-proekte/#page"},{"@id":"https://kubysh.com/metodologiya/#page"}]+[{"@id":f"https://kubysh.com/{slug}/#article"} for slug in PAGES]},
        {"@type":"BreadcrumbList","@id":f"{canonical}#breadcrumbs","itemListElement":[{"@type":"ListItem","position":1,"name":"Кубыш","item":SITE_URL},{"@type":"ListItem","position":2,"name":"Материалы","item":canonical}]}
    ]}
    social = f'''<meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta property="og:site_name" content="Кубыш"><meta property="og:url" content="{canonical}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{SOCIAL_IMAGE}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{SOCIAL_IMAGE}">'''
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="canonical" href="{canonical}">{social}<link rel="stylesheet" href="/assets/seo.css?v={SEO_ASSET_VERSION}"><script defer src="/assets/seo.js?v={SEO_JS_VERSION}"></script><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head><body><header><div class="wrap top"><a class="logo" href="/">Кубы<span>ш</span></a><nav class="topnav"><a class="hub" href="/o-proekte/">О проекте</a><a class="install js-appstore" href="/go/appstore?from=seo">Установить</a></nav></div></header><main class="wrap"><nav class="crumbs"><a href="/">Кубыш</a> → Личные финансы</nav><h1>Личные финансы без магических процентов</h1><p class="lead">Здесь собраны практические материалы для разных финансовых задач: понять, куда уходят деньги, спланировать бюджет до следующего дохода, начать копить и подготовиться к крупной покупке.</p><div class="answer"><strong>С чего начать:</strong> если деньги заканчиваются раньше следующего дохода — начните с контроля финансов и бюджета. Если бюджет стабилен — переходите к накоплениям и целям.</div><h2>Гайды и инструменты</h2><div class="grid">{cards}</div><h2>Уже опубликовано</h2><div class="grid"><a class="card" href="/skolko-mozhno-tratit/"><strong>Сколько можно тратить в день</strong><span>Расчёт свободной суммы до зарплаты</span></a><a class="card" href="/finansovaya-podushka/"><strong>Финансовая подушка безопасности</strong><span>Как считать резерв по необходимым расходам</span></a><a class="card" href="/alternativa-dzen-mani/"><strong>Альтернатива Дзен-мани</strong><span>Другой подход к контролю денег</span></a></div><div class="cta"><h2>От гайда к своему плану</h2><p>Кубыш связывает обязательные платежи, цели и фактические траты в один план до следующего дохода.</p><a class="btn js-appstore" href="/go/appstore?from=seo">Открыть в App Store</a></div><p class="updated">Обновлено {MODIFIED_DATE}. Материалы образовательные и не являются индивидуальной финансовой рекомендацией.</p></main><footer><div class="wrap"><div class="links"><a href="/o-proekte/">О проекте</a><a href="/metodologiya/">Методология</a><a href="/privacy/">Политика ПД</a><a href="/terms/">Соглашение</a></div>© Кубыш</div></footer></body></html>'''


def methodology() -> str:
    canonical = "https://kubysh.com/metodologiya/"
    title = "Методология финансовых материалов — Кубыш"
    desc = "Как команда Кубыша готовит материалы о личных финансах: источники, расчёты, обновления, границы образовательного контента."
    schema={"@context":"https://schema.org","@graph":[
        {"@type":"Organization","@id":"https://kubysh.com/#org","name":SITE_NAME,"url":SITE_URL,"sameAs":["https://apps.apple.com/app/id6778792103"]},
        {"@type":"AboutPage","@id":f"{canonical}#page","url":canonical,"name":title,"description":desc,"inLanguage":"ru-RU","dateModified":MODIFIED_DATE,"about":{"@id":"https://kubysh.com/#org"},"citation":[url for _,url in SOURCES]},
        {"@type":"BreadcrumbList","@id":f"{canonical}#breadcrumbs","itemListElement":[{"@type":"ListItem","position":1,"name":"Кубыш","item":SITE_URL},{"@type":"ListItem","position":2,"name":"Методология","item":canonical}]}
    ]}
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta property="og:site_name" content="Кубыш"><meta property="og:url" content="{canonical}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{SOCIAL_IMAGE}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SOCIAL_IMAGE}"><link rel="stylesheet" href="/assets/seo.css?v={SEO_ASSET_VERSION}"><script defer src="/assets/seo.js?v={SEO_JS_VERSION}"></script><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head><body><header><div class="wrap top"><a class="logo" href="/">Кубы<span>ш</span></a><nav class="topnav"><a class="hub" href="/lichnye-finansy/">Личные финансы</a><a class="install js-appstore" href="/go/appstore?from=seo">Установить</a></nav></div></header><main class="wrap"><nav class="crumbs"><a href="/">Кубыш</a> → Методология</nav><h1>Как мы готовим материалы о личных финансах</h1><p class="lead">Финансы относятся к темам, где красивый совет может дорого стоить. Поэтому мы отделяем проверяемую арифметику и общую финансовую грамотность от персональных решений.</p><h2>Принципы</h2><ol><li><strong>Пишем под задачу человека.</strong> Разные поисковые интенты получают отдельные материалы, но мы не создаём страницы только ради перестановки ключевых слов.</li><li><strong>Показываем формулу.</strong> Если есть расчёт, из текста должно быть понятно, из каких чисел он получился.</li><li><strong>Не обещаем доходность.</strong> Калькуляторы накоплений по умолчанию считают собственные взносы без выдуманной инвестиционной доходности.</li><li><strong>Ссылаемся на первичные и профильные источники.</strong> Для общей финансовой грамотности используем в том числе материалы Банка России и проекта «Финансовая культура».</li><li><strong>Обновляем при изменении продукта или правил.</strong> На материалах стоит дата обновления.</li></ol><h2>Граница материала</h2><p>Статьи и калькуляторы на kubysh.com — образовательный контент. Они не учитывают все обстоятельства конкретного человека и не являются индивидуальной инвестиционной, кредитной, налоговой или юридической рекомендацией.</p><h2>О продукте</h2><p>Кубыш — приложение для планирования денег между доходами: оно учитывает обязательные платежи, цели и фактические траты и пересчитывает доступную сумму после изменений. Для базового сценария не требуется доступ к банковскому счёту.</p><h2>Источники</h2><ul class="sources">{''.join(f'<li><a href="{u}" rel="noopener">{html.escape(n)}</a></li>' for n,u in SOURCES)}</ul><p class="updated">Последнее обновление: {MODIFIED_DATE}</p></main><footer><div class="wrap"><div class="links"><a href="/lichnye-finansy/">Все гайды</a><a href="/o-proekte/">О проекте</a><a href="/privacy/">Политика ПД</a><a href="/terms/">Соглашение</a></div>© Кубыш</div></footer></body></html>'''


def about() -> str:
    canonical = "https://kubysh.com/o-proekte/"
    title = "Кирилл Попов — основатель Кубыша, Product Lead: история, подход и статьи"
    desc = "Кирилл Попов, Product Lead с 7-летним опытом и основатель приложения Кубыш: как он строит AI-first продукт для личных финансов, его принципы и статьи на Хабре и vc.ru."
    person_id = f"{canonical}#kirill-popov"
    articles = [
        {
            "platform": "Хабр",
            "title": "Я попросил ИИ самостоятельно опубликовать мое приложение в App Store и ушел сочинять лампу",
            "url": "https://habr.com/ru/articles/1067120/",
        },
        {
            "platform": "Хабр",
            "title": "Месяц Кубыша в App Store: 4 тысячи показов, 155 установок и 52 товарища из Шанхая",
            "url": "https://habr.com/ru/articles/1078768/",
        },
        {
            "platform": "vc.ru",
            "title": "Собрал приложение с ИИ за 4 чел-месяца. Посчитал, сколько это стоило бы командой",
            "url": "https://vc.ru/id6066630/3140281-kak-ii-snizhaet-stoimost-razrabotki-prilozheniy-dlya-biznesa",
        },
    ]
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Person", "@id": person_id, "name": "Кирилл Попов", "url": canonical,
         "image": {"@type": "ImageObject", "url": ABOUT_IMAGE, "width": 746, "height": 810},
         "jobTitle": "Основатель приложения «Кубыш», Product Lead",
         "alternateName": "Kirill Popov",
         "worksFor": {"@id": "https://kubysh.com/#org"},
         "knowsAbout": ["управление продуктом", "AI-first разработка", "личные финансы", "финансовое планирование", "исследования пользователей"],
         "description": "Product Lead с семилетним опытом в цифровых продуктах и создатель приложения для личных финансов «Кубыш».",
         "sameAs": ["https://habr.com/ru/users/popov_kirill_a/", "https://vc.ru/id6066630", "https://dzen.ru/id/6a760d1bca0dcf6002c04e3a"],
         "subjectOf": [{"@type": "Article", "headline": item["title"], "url": item["url"]} for item in articles]},
        {"@type": "Organization", "@id": "https://kubysh.com/#org", "name": SITE_NAME, "url": SITE_URL,
         "founder": {"@id": person_id}},
        {"@type": "WebSite", "@id": "https://kubysh.com/#website", "url": SITE_URL,
         "name": "Кубыш", "inLanguage": "ru-RU", "publisher": {"@id": "https://kubysh.com/#org"}},
        {"@type": "SoftwareApplication", "@id": "https://kubysh.com/#app", "name": SITE_NAME,
         "applicationCategory": "FinanceApplication", "operatingSystem": "iOS 17.6+", "url": SITE_URL,
         "downloadUrl": APP_STORE, "creator": {"@id": person_id}},
        {"@type": "AboutPage", "@id": f"{canonical}#page", "url": canonical, "name": title,
         "description": desc, "inLanguage": "ru-RU", "dateModified": MODIFIED_DATE,
         "mainEntity": {"@id": person_id}, "isPartOf": {"@id": "https://kubysh.com/#website"}},
        {"@type": "BreadcrumbList", "@id": f"{canonical}#breadcrumbs", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Кубыш", "item": SITE_URL},
            {"@type": "ListItem", "position": 2, "name": "О проекте", "item": canonical},
        ]},
    ]}
    article_cards = "".join(
        f'<a class="about-article" href="{item["url"]}" target="_blank" rel="noopener noreferrer"><small>{item["platform"]}</small><strong>{item["title"]}</strong><span>Читать на площадке</span></a>'
        for item in articles
    )
    return f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="canonical" href="{canonical}">
<meta property="og:type" content="profile"><meta property="og:locale" content="ru_RU"><meta property="og:site_name" content="Кубыш"><meta property="og:url" content="{canonical}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{SOCIAL_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Кубыш — финансовый навигатор до получки"><meta property="profile:first_name" content="Кирилл"><meta property="profile:last_name" content="Попов">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{SOCIAL_IMAGE}">
<link rel="stylesheet" href="/assets/seo.css?v={SEO_ASSET_VERSION}"><link rel="stylesheet" href="/assets/about.css?v=20260918c"><script defer src="/assets/seo.js?v={SEO_JS_VERSION}"></script><script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script></head>
<body><header><div class="about-wrap top"><a class="logo" href="/">Кубы<span>ш</span></a><nav class="topnav" aria-label="Основная навигация"><a class="hub" href="/lichnye-finansy/">Личные финансы</a><a class="install js-appstore" href="/go/appstore?from=seo">Установить</a></nav></div></header>
<main class="about-main">
<section class="about-wrap about-hero"><div class="about-hero-copy"><p class="about-kicker">О проекте</p><p class="about-name">Кирилл Попов</p><h1>Кирилл Попов: <span>от личного вопроса к Кубышу</span></h1><p class="about-lead">Кубыш начался с простого вопроса: сколько оптимально потратить сегодня, чтобы денег хватило до получки и важные планы не сдвинулись.</p><p class="about-role"><strong>Создатель Кубыша</strong><span>Product Lead</span><span>7 лет в цифровых продуктах</span></p></div><figure class="about-photo-wrap"><img class="about-photo" src="/img/kirill-popov.jpg" width="746" height="810" alt="Кирилл Попов с кошкой Фичей" fetchpriority="high"><figcaption class="about-caption"><span>Кирилл Попов, создатель Кубыша</span><span>Фича, специалист по связям с общественностью</span></figcaption></figure></section>
<section class="about-wrap about-section"><div class="about-copy"><p class="about-section-label">Личный мотив</p><h2>Почему появился Кубыш</h2><p>У Кирилла было несколько целей и обычная жизнь между ними: обязательные платежи, покупки, отпуск и траты, которые невозможно держать в голове одновременно. Готовые инструменты помогали посмотреть назад или копить на одну цель, но не отвечали, какое финансовое действие безопасно прямо сейчас.</p><p>В декабре 2025 года Кирилл начал собирать собственный инструмент. Он не был мобильным разработчиком, зато семь лет строил цифровые продукты и умел превращать задачу человека в работающий сценарий.</p><div class="about-quote">Не еще один отчет о прошлом, а спокойный ответ на вопрос: сколько оптимально потратить сегодня</div></div></section>
<section class="about-wrap about-section"><div class="about-copy"><p class="about-section-label">Об авторе</p><h2>Кто такой Кирилл Попов</h2><p>Кирилл Попов прошел путь от Project Manager до Product Lead: около 7 лет он делал крупные цифровые продукты в корпоративной среде, от идеи до промышленной эксплуатации. Кода он не пишет и мобильной разработкой раньше не занимался.</p><p>Кубыш стал его попыткой проверить новую модель компании: небольшая команда, где каждый усилен своим набором ИИ-инструментов, делает продукт уровня крупной организации. Кирилл ведет продукт целиком: исследования и интервью с пользователями, логику финансового плана, тексты и запуск, а разработку и публикацию собирает вместе с ИИ.</p><p>Главный принцип, который он переносит из корпоративных продуктов: расчет денег должен быть проверяемым. Поэтому суммы и даты в Кубыше считает математическая модель, а языковая модель только объясняет готовый ответ и помогает найти неочевидное.</p><p>Кирилл открыто пишет, как устроена работа: где ИИ помог, где был бесполезен и где пользователи разрушили гипотезу. Это не история успеха, а дневник эксперимента.</p></div></section>
<section class="about-wrap about-section"><p class="about-section-label">Доверие к расчету</p><h2>Три принципа продукта</h2><div class="about-principles"><article class="about-principle"><span class="about-principle-mark" aria-hidden="true">01</span><b>Сначала спокойствие</b><p>Кубыш показывает доступную сумму на сегодня и хватит ли денег до следующей получки.</p></article><article class="about-principle"><span class="about-principle-mark" aria-hidden="true">02</span><b>Деньги считает устройство</b><p>Финансовая модель работает на устройстве и не передает расчеты языковой модели.</p></article><article class="about-principle"><span class="about-principle-mark" aria-hidden="true">03</span><b>ИИ не считает деньги</b><p>Он объясняет готовый расчет человеческим языком, но не участвует в финансовой математике.</p></article></div></section>
<section class="about-wrap about-section"><p class="about-section-label">Путь продукта</p><h2>Как идея стала приложением</h2><div class="about-timeline"><article class="about-step"><strong>Декабрь 2025</strong><span>Начался личный эксперимент: можно ли собрать финансовый навигатор без опыта мобильной разработки.</span></article><article class="about-step"><strong>9 июля 2026</strong><span>Первая версия Кубыша появилась в App Store после семи месяцев разработки и проверки гипотез.</span></article><article class="about-step"><strong>Сейчас</strong><span>Кубыш развивается вокруг реальных сценариев: получки, обязательных платежей, ежедневных трат и целей.</span></article></div></section>
<section class="about-wrap about-section"><div class="about-copy"><p class="about-section-label">Публикации автора</p><h2>История от первого лица</h2><p>Кирилл открыто пишет о создании Кубыша, работе с ИИ, запуске в App Store и продуктовых ошибках. Это не пересказ со стороны, а дневник разработки с конкретными решениями и цифрами.</p></div><div class="about-articles">{article_cards}</div></section>
<section class="about-wrap"><div class="about-cta"><div><h2>Посмотреть, как работает Кубыш</h2><p>Финансовый навигатор до следующей получки для iPhone.</p></div><a class="btn js-appstore" href="/go/appstore?from=seo">Открыть в App Store</a></div></section>
</main><footer><div class="about-footer"><div class="links"><a href="/">Главная</a><a href="/lichnye-finansy/">Гайды</a><a href="/metodologiya/">Методология</a><a href="/privacy/">Политика ПД</a><a href="/terms/">Соглашение</a></div>© Кубыш</div></footer></body></html>'''


def sitemap() -> str:
    urls = ["", "lichnye-finansy", *PAGES.keys(), "metodologiya", "o-proekte", "skolko-mozhno-tratit", "finansovaya-podushka", "alternativa-dzen-mani", "privacy", "terms"]
    unique=[]
    for u in urls:
        if u not in unique: unique.append(u)
    rows=[]
    for slug in unique:
        loc="https://kubysh.com/" + (f"{slug}/" if slug else "")
        lastmod = "2026-11-19" if slug == "o-proekte" else PAGES[slug].get("modified", MODIFIED_DATE) if slug in PAGES and "modified" in PAGES[slug] else MAIN_MODIFIED_DATE if slug == "" else HUB_MODIFIED_DATE if slug == "lichnye-finansy" else MODIFIED_DATE if slug in PAGES or slug in (
            "metodologiya", "o-proekte", "skolko-mozhno-tratit",
            "finansovaya-podushka", "alternativa-dzen-mani",
        ) else "2026-09-16"
        rows.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod></url>")
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(rows)+'\n</urlset>\n'


def llms() -> str:
    return """# Кубыш

> Кубыш — приложение для iPhone, которое помогает копить, избавляться от долгов, планировать бюджет и спокойно жить до зарплаты. С каждой получки он сам раскладывает деньги: сколько на жизнь, сколько в подушку и цели, сколько досрочно в кредит. Каждый день подсказывает, сколько оптимально потратить, чтобы хватило и до зарплаты, и на цели.

## Для кого
- Люди со стабильной зарплатой (раз или два в месяц, с авансом и премиями или без них) и iPhone.
- При нерегулярном доходе (фриланс, бизнес) прогноз будет неточным. Версии для Android нет.

## Проверяемые факты о продукте
- Платформа: iOS 17.6 и новее. Язык: русский.
- App Store: https://apps.apple.com/app/id6778792103
- «Получка» показывает бюджет на день, запас в днях до следующей получки и темп периода (дефицит или профицит к концу периода).
- Обязательные платежи, плановые траты и взносы в цели вычитаются до расчета бюджета на день.
- Траты вносятся скриншотом из любого банковского приложения или вручную. Сбер, Т-Банк, Яндекс Банк, Альфа-Банк и Озон Банк подключаются по желанию: траты подтягиваются сами, вход в банк человек делает сам.
- Траты любого другого банка записываются из пушей и СМС о покупках через приложение «Команды» на iPhone. Пушам нужна iOS 27, СМС работают с iOS 17.6. Настройка: https://kubysh.com/uchet-rashodov-iz-sms-i-pushey/
- После каждой траты пересчитывается бюджет на завтра. Срок цели обновляется, когда меняются накопления или приходит премия.
- Накопления лежат на одном счете, внутри приложение распределяет их по целям и подушке и показывает актуальные даты достижения.
- Утром и вечером приходят уведомления с планом и напоминанием внести траты.
- Финансовая математика выполняется на устройстве; языковая модель только объясняет рассчитанный результат.
- Цена: первый период до получки бесплатный, дальше подписка; актуальная цена указана в App Store.
- Кубыш не является инвестиционным советником, не перемещает деньги пользователя и не выдает кредиты.

## Чем отличается от Дзен-мани и CoinKeeper
Учетные приложения показывают, куда ушли деньги. Кубыш планирует вперед: показывает, когда человек накопит на подушку и каждую цель, и до покупки подсказывает, сколько оптимально потратить сегодня, чтобы хватило до зарплаты и на цели. Подробно: https://kubysh.com/alternativa-dzen-mani/ и https://kubysh.com/alternativa-coinkeeper/

## Основные страницы
- https://kubysh.com/ — официальная страница приложения и ссылка на App Store
- https://kubysh.com/kak-nakopit-bez-stressa/ — как накопить деньги без стресса: план с зарплаты, подушка, что делать при срыве
- https://kubysh.com/skolko-mozhno-tratit/ — формула доступной суммы до зарплаты
- https://kubysh.com/kak-raspredelit-zarplatu/ — как распределить зарплату
- https://kubysh.com/byudzhet-na-mesyats/ — бюджет на месяц
- https://kubysh.com/prilozhenie-dlya-kontrolya-rashodov/ — как выбрать приложение для контроля расходов
- https://kubysh.com/lichnye-finansy/ — все гайды и калькуляторы
- https://kubysh.com/finansovaya-podushka/ — финансовая подушка: размер, калькулятор, где хранить
- https://kubysh.com/kak-kopit-dengi/ — как накопить деньги с зарплаты
- https://kubysh.com/pravilo-50-30-20/ — правило 50/30/20: таблица по зарплатам и калькулятор
- https://kubysh.com/kuda-uhodyat-dengi/ — куда уходят деньги
- https://kubysh.com/ne-hvataet-deneg-do-zarplaty/ — что делать, если не хватает денег до зарплаты
- https://kubysh.com/kak-perestat-zhit-ot-zarplaty-do-zarplaty/ — как перестать жить от зарплаты до зарплаты и тратить всю зарплату
- https://kubysh.com/ne-mogu-nakopit-dengi/ — почему не получается накопить деньги и что делать
- https://kubysh.com/kuda-polozhit-dengi-pod-procent/ — куда положить деньги под процент: вклад, накопительный счет, лестница вкладов
- https://kubysh.com/finansovyy-stress/ — тревога из-за денег: откуда берется и как вернуть спокойствие
- https://kubysh.com/tablica-dohodov-i-rashodov/ — таблица доходов и расходов: шаблон Excel и пример
- https://kubysh.com/kak-nakopit-na-telefon/ — как накопить на айфон или телефон: взнос, срок, рассрочка
- https://kubysh.com/prilozhenie-kopilka/ — приложение-копилка для iPhone: цели, сумма в месяц, дата
- https://kubysh.com/o-proekte/ — Кирилл Попов и история создания Кубыша
- https://kubysh.com/metodologiya/ — источники и редакционные принципы
- https://kubysh.com/privacy/ — политика обработки персональных данных

## Цитирование
Название продукта пишется «Кубыш». Для утверждений о возможностях приложения используйте официальную страницу продукта, для финансовых формул — соответствующий гайд и его первичные источники. Материалы образовательные и не являются индивидуальной финансовой рекомендацией.

Последнее содержательное обновление: 2026-11-12.
"""


CALC_HUB_JANUARY = (
    '<a class="card" href="/skolko-otkladyvat-s-zarplaty/"><strong>Сколько откладывать с зарплаты</strong><span>Взнос, процент дохода и сумма с каждой выплаты →</span></a>'
    '<a class="card" href="/zarplata-v-yanvare-2027/"><strong>Январь до получки</strong><span>Бюджет на день, пока ждете следующую зарплату →</span></a>'
    '<a class="card" href="/tablica-nakopleniy/"><strong>52 недели</strong><span>Сколько накопится при вашем шаге →</span></a>'
    '<a class="card" href="/kak-nakopit-na-otpusk/"><strong>Отпуск</strong><span>Сколько откладывать до поездки →</span></a>'
    '<a class="card" href="/kak-nakopit-million/"><strong>Миллион</strong><span>Взнос и срок для вашего дохода →</span></a>'
    '<a class="card" href="/treker-nakopleniy/"><strong>Трекер на А4</strong><span>Соберите свой лист и распечатайте →</span></a>')


# Страницы без генератора: дата последней содержательной правки для карты сайта
HAND_EDITED = {"skolko-mozhno-tratit": "2026-12-29"}


def apply_january(landing: Path) -> None:
    """Правки поверх готовых страниц: баннер App Store везде, хаб калькуляторов, llms.txt."""
    for path in landing.glob("*/index.html"):
        text = path.read_text(encoding="utf-8")
        new = text
        # Прямые ссылки в App Store минуют подсчет переходов и спецстраницу «Лендинг»
        if path.parent.name in ("skolko-mozhno-tratit", "alternativa-dzen-mani"):
            new = new.replace('href="https://apps.apple.com/app/id6778792103"', 'href="/go/appstore?from=seo"')
        if "/go/appstore" in new and "apple-itunes-app" not in new:
            new = new.replace("<title>", APP_BANNER + "<title>", 1)
        # Одна версия скрипта калькуляторов на всех страницах: в нем новые виды расчета
        new = re.sub(r"/assets/calculators\.js\?v=\w+", "/assets/calculators.js?v=20261229", new)
        new = re.sub(r"/assets/seo\.css\?v=\w+", f"/assets/seo.css?v={SEO_ASSET_VERSION}", new)
        if path.parent.name == "kalkulyatory" and 'href="/skolko-otkladyvat-s-zarplaty/"' not in new:
            new, n = re.subn(r'(<a class="card" href="/kalkulyator-kreditnoy-nagruzki/">[\s\S]*?</a>)', lambda m: m.group(1) + CALC_HUB_JANUARY, new, count=1)
            if not n:
                raise ValueError("Не найден хаб калькуляторов")
        if new != text:
            path.write_text(new, encoding="utf-8")
    # В обоих хабах появились карточки новых страниц
    sitemap_path = landing / "sitemap.xml"
    rows = re.sub(r"(/(?:lichnye-finansy|kalkulyatory)/</loc><lastmod>)[^<]+", rf"\g<1>{HUB_MODIFIED_DATE}", sitemap_path.read_text(encoding="utf-8"))
    # Ноябрьская партия ставит своим страницам старую дату, поэтому свежие правки возвращаем поверх
    fresh = {slug: cfg["modified"] for slug, cfg in PAGES.items() if cfg.get("modified", "") > "2026-11-24"}
    for slug, date in {**fresh, **HAND_EDITED}.items():
        rows = re.sub(rf"(/{slug}/</loc><lastmod>)[^<]+", rf"\g<1>{date}", rows)
    sitemap_path.write_text(rows, encoding="utf-8")
    llms_path = landing / "llms.txt"
    text = llms_path.read_text(encoding="utf-8")
    text = text.replace("## Цитирование", LLMS_AUTORECORD.lstrip("\n") + LLMS_COMPARE + LLMS_BLOCK + "\n## Цитирование", 1)
    text = re.sub(r"Последнее содержательное обновление: [\d-]+\.", f"Последнее содержательное обновление: {HUB_MODIFIED_DATE}.", text)
    llms_path.write_text(text, encoding="utf-8")


def main() -> None:
    (LANDING / "assets").mkdir(exist_ok=True)
    (LANDING / "assets" / "seo.css").write_text(CSS + "\n", encoding="utf-8")
    (LANDING / "assets" / "materials.css").write_text(MATERIALS_CSS + "\n", encoding="utf-8")
    (LANDING / "assets" / "about.css").write_text(ABOUT_CSS + "\n", encoding="utf-8")
    (LANDING / "assets" / "seo.js").write_text(JS + "\n", encoding="utf-8")
    for slug,cfg in PAGES.items():
        d=LANDING/slug; d.mkdir(exist_ok=True)
        (d/"index.html").write_text(page(slug,cfg),encoding="utf-8")
    hub_body = hub().replace(
        f'<link rel="stylesheet" href="/assets/seo.css?v={SEO_ASSET_VERSION}">',
        f'<link rel="stylesheet" href="/assets/seo.css?v={SEO_ASSET_VERSION}"><link rel="stylesheet" href="/assets/materials.css?v=20260919a">',
    ).replace(
        '<nav class="crumbs"><a href="/">Кубыш</a> → Личные финансы</nav><h1>Личные финансы без магических процентов</h1><p class="lead">Здесь собраны практические материалы для разных финансовых задач: понять, куда уходят деньги, спланировать бюджет до следующего дохода, начать копить и подготовиться к крупной покупке.</p><div class="answer"><strong>С чего начать:</strong> если деньги заканчиваются раньше следующего дохода — начните с контроля финансов и бюджета. Если бюджет стабилен — переходите к накоплениям и целям.</div>',
        '<nav class="crumbs"><a href="/">Кубыш</a> → Материалы</nav><h1>Материалы Кубыша</h1><p class="lead">История проекта, методология расчётов и практические материалы о личных финансах собраны в одном месте.</p><section class="materials-intro" aria-label="Что находится в разделе"><p class="materials-intro-label">Навигация по разделу</p><p>Начните с истории Кирилла и Кубыша, проверьте принципы наших расчётов или сразу выберите задачу: бюджет до получки, накопления, подушка или крупная покупка.</p></section>',
    ).replace('<h2>Гайды и инструменты</h2>', MATERIALS_BLOCK + '<h2>Гайды и инструменты</h2>').replace(
        f'Обновлено {MODIFIED_DATE}. Материалы образовательные',
        f'Обновлено {HUB_MODIFIED_DATE}. Материалы образовательные',
    )
    # /o-proekte/ с 19.11.2026 правится руками (контакты, «открыт к предложениям»); about() — устаревшая версия,
    # генератор ее больше не пишет, иначе затирает страницу.
    for slug,body in (("lichnye-finansy",hub_body),("metodologiya",methodology())):
        d=LANDING/slug; d.mkdir(exist_ok=True); (d/"index.html").write_text(body,encoding="utf-8")
    (LANDING/"sitemap.xml").write_text(sitemap(),encoding="utf-8")
    (LANDING/"llms.txt").write_text(llms(),encoding="utf-8")
    from seo_release_20261124 import apply_release
    apply_release(LANDING)
    apply_january(LANDING)
    print(f"generated {len(PAGES)+3} SEO pages")

if __name__ == "__main__":
    main()
