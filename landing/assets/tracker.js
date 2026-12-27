"use strict";
// Сумма раскладывается по клеткам целыми рублями: остаток от деления уходит в первые клетки.
function trackerCells(sum,count){const base=Math.floor(sum/count),extra=sum-base*count;return Array.from({length:count},(_,i)=>base+(i<extra?1:0));}
if(typeof module!=="undefined")module.exports={trackerCells};
if(typeof document!=="undefined"){const root=document.querySelector("[data-tracker]");if(root){
 const $=(id)=>document.getElementById(id),name=$("tr-name"),sum=$("tr-sum"),cells=$("tr-cells"),sheet=$("tr-sheet"),note=$("tr-note"),print=$("tr-print");
 const money=(n)=>n.toLocaleString("ru-RU")+" ₽";
 const add=(tag,text,parent)=>{const el=document.createElement(tag);el.textContent=text;parent.appendChild(el);return el;};
 const render=()=>{const total=sum.valueAsNumber,count=Number(cells.value);sheet.textContent="";
  if(!sum.validity.valid||!Number.isInteger(total)){print.disabled=true;note.textContent="Введите сумму от 100 до 100 000 000 ₽ без копеек.";return;}
  print.disabled=false;const values=trackerCells(total,count);
  note.textContent="Одна клетка: "+money(values[count-1])+(values[0]!==values[count-1]?" или на рубль больше":"")+". Лист печатается на одной странице А4.";
  add("b",name.value.trim()||"Моя цель",sheet);add("span","Цель: "+money(total)+". Отложили сумму, закрасили клетку.",sheet);
  const grid=document.createElement("div");grid.className="tracker-grid";values.forEach((v)=>add("i",v.toLocaleString("ru-RU"),grid));sheet.appendChild(grid);add("em","kubysh.com",sheet);};
 root.addEventListener("input",render);root.addEventListener("change",render);
 print.addEventListener("click",()=>{document.body.classList.add("tracker-print");window.print();});
 window.addEventListener("afterprint",()=>document.body.classList.remove("tracker-print"));
 render();}}
