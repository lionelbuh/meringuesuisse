(function(){
  var S=window.SITE, KEY="ms_cart_v1";
  if(S.salesOpen)document.documentElement.classList.add("sales-open");
  var promoOn=S.freeBoxSignup&&!(S.freeBoxUntil&&Date.now()>=Date.parse(S.freeBoxUntil));if(promoOn)document.documentElement.classList.add("promo-on");else try{var sp=JSON.parse(sessionStorage.getItem("ms_promo_v1"));if(sp&&sp.giveaway)sessionStorage.removeItem("ms_promo_v1")}catch(e){}
  var $=function(s,r){return (r||document).querySelector(s)};
  // ---- seasonal banner (config.holidayNotice), hidden automatically after its end date
  (function(){var h=S.holidayNotice;if(!h||!h.html||document.getElementById("thanks"))return;
    if(h.until&&Date.now()>=Date.parse(h.until))return;
    var el=document.createElement("div");el.className="holiday-bar";el.setAttribute("role","note");el.innerHTML=h.html;
    var ref=document.querySelector(".promo-bar")||document.querySelector(".site-header");if(ref)ref.parentNode.insertBefore(el,ref)})();
  var money=function(n){return "$"+Number(n).toFixed(2)};
  var load=function(){try{return JSON.parse(localStorage.getItem(KEY))||[]}catch(e){return[]}};
  var save=function(c){try{localStorage.setItem(KEY,JSON.stringify(c))}catch(e){}; count();};
  function count(){var n=load().reduce(function(a,l){return a+l.qty},0);var el=$("#cart-count");if(el)el.textContent=n;}
  function sizes(){return S.product.sizes.filter(function(s){return s.enabled})}
  function flavors(){return S.product.flavors.filter(function(f){return f.enabled})}
  function size(id){return S.product.sizes.find(function(s){return s.id===id})}
  function flavor(id){return S.product.flavors.find(function(f){return f.id===id})}
  function boxes(c){return c.reduce(function(a,l){return a+l.qty},0)}
  function shipping(n){if(!n)return 0;var t=(S.shippingTiers||[]).find(function(t){return t.maxBoxes==null||n<=t.maxBoxes});return t?t.price:null}
  function unitPrice(sizeId,flavorId){var s=size(sizeId),f=flavor(flavorId);return (s&&s.id==="box-9"&&f&&f.price)?f.price:(s?s.price:0)}
  function fromPrice(){var ps=flavors().map(function(f){return unitPrice(sizes()[0].id,f.id)});return Math.min.apply(null,ps)}
  function esc(t){var d=document.createElement("div");d.textContent=t;return d.innerHTML}

  // nav
  var mb=$(".menu-btn");if(mb)mb.addEventListener("click",function(){var u=$("#menu");var o=u.classList.toggle("open");mb.setAttribute("aria-expanded",o)});
  count();

  // footer / contact links from config
  document.querySelectorAll("[data-email]").forEach(function(a){a.href="mailto:"+S.contactEmail;a.textContent=S.contactEmail});
  document.querySelectorAll("[data-instagram]").forEach(function(li){if(S.instagramUrl){li.hidden=false;li.querySelector("a").href=S.instagramUrl}else li.hidden=true});
  document.querySelectorAll("[data-price]").forEach(function(el){el.textContent=money(fromPrice())});

  // ---- shop page
  var shop=$("#shop");
  if(shop){
    var sz=$("#sizes"),fl=$("#flavors"),price=$("#price");
    sz.innerHTML=sizes().map(function(s,i){return '<input type="radio" name="size" id="s-'+s.id+'" value="'+s.id+'"'+(i===0?' checked':'')+'><label for="s-'+s.id+'">'+esc(s.label)+'</label>'}).join("");
    fl.innerHTML=flavors().map(function(f,i){return '<input type="radio" name="flavor" id="f-'+f.id+'" value="'+f.id+'"'+(i===0?' checked':'')+'><label for="f-'+f.id+'">'+esc(f.name)+'</label>'}).join("");
    if(sizes().length<2)$("#size-field").hidden=true;
    var upd=function(){var fsel=$('input[name=flavor]:checked');price.textContent=money(unitPrice($('input[name=size]:checked').value,fsel?fsel.value:null))};
    sz.addEventListener("change",upd);upd();
    var q=$("#qty");
    $("#minus").onclick=function(){q.value=Math.max(1,+q.value-1)};
    $("#plus").onclick=function(){q.value=Math.min(20,+q.value+1)};
    // flavor photo + subtitle follow the selected flavor
    var flavorImg={
      classic:{src:"images/hero.jpg",alt:"Kraft box of nine classic Swiss meringues in sage-green cups"},
      coffee:{src:"images/coffee-open.jpg",alt:"Open kraft box of nine coffee meringues",pos:"30% 50%",gallery:[
        {src:"images/coffee-open.jpg",alt:"Open kraft box of nine coffee meringues",pos:"30% 50%"},
        {src:"images/coffee-tied.jpg?v=3",alt:"Box of coffee meringues tied with twine and a Coffee Meringue tag",pos:"50% 50%"},
        {src:"images/coffee-closeup.jpg",alt:"Close-up of a coffee meringue beside coffee beans",pos:"40% 50%"}]},
      chocolate:{src:"images/choc-open.jpg",alt:"Open kraft box of nine chocolate meringues dusted with cocoa",pos:"30% 50%",gallery:[
        {src:"images/choc-open.jpg",alt:"Open kraft box of nine chocolate meringues dusted with cocoa",pos:"30% 50%"},
        {src:"images/choc-tied.jpg?v=3",alt:"Box of chocolate meringues tied with twine and a Meringue Suisse tag",pos:"30% 50%"},
        {src:"images/choc-closeup.jpg",alt:"Close-up of a chocolate meringue dusted with cocoa",pos:"50% 50%"},
        {src:"images/chocolate.jpg?v=3",alt:"Chocolate meringues in their box beside pieces of dark chocolate and an espresso",pos:"25% 50%"}]}
    };
    // small photos under the main photo: per-flavor set when defined, else the default set
    var thumbsEl=$(".thumbs"),defaultThumbs=thumbsEl?thumbsEl.innerHTML:"";
    var setMain=function(g){var im=$("#main-img");im.src=g.src;im.alt=g.alt;im.style.objectPosition=g.pos||""};
    var setGallery=function(list){
      if(!thumbsEl)return;
      thumbsEl.innerHTML=list?list.map(function(g,i){return '<button type="button" aria-pressed="'+(i===0)+'" data-src="'+g.src+'" data-alt="'+esc(g.alt)+'" data-pos="'+(g.pos||"")+'"><img src="'+g.src+'" alt="Show photo '+(i+1)+'"'+(g.pos?' style="object-position:'+g.pos+'"':'')+'></button>'}).join(""):defaultThumbs;
    };
    var showFlavor=function(id){
      var f=flavor(id),line=$("#flavor-line");if(f&&line)line.textContent=f.name+" Swiss Meringue";
      var m=flavorImg[id];if(!m)return;setGallery(m.gallery);setMain(m);
      document.querySelectorAll(".thumbs button").forEach(function(x){x.setAttribute("aria-pressed",x.dataset.src===m.src)});
    };
    fl.addEventListener("change",function(){showFlavor($('input[name=flavor]:checked').value);upd()});
    // load the flavor photos in the background so switching flavor is instant
    var preload=function(){Object.keys(flavorImg).forEach(function(k){[flavorImg[k]].concat(flavorImg[k].gallery||[]).forEach(function(g){var i=new Image();i.src=g.src})})};
    if(document.readyState==="complete")preload();else window.addEventListener("load",preload);
    // preselect flavor from ?flavor=
    var p=new URLSearchParams(location.search).get("flavor");if(p&&$("#f-"+p)){$("#f-"+p).checked=true;showFlavor(p);upd()}
    $("#add").onclick=function(){
      var c=load(),s=$('input[name=size]:checked').value,f=$('input[name=flavor]:checked').value,n=Math.max(1,Math.min(20,parseInt(q.value)||1));
      var ex=c.find(function(l){return l.size===s&&l.flavor===f});
      if(ex)ex.qty=Math.min(20,ex.qty+n);else c.push({size:s,flavor:f,qty:n});
      save(c);var m=$("#added");m.classList.add("show");m.focus&&m.focus();
    };
    if(thumbsEl)thumbsEl.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;
      setMain({src:b.dataset.src,alt:b.dataset.alt,pos:b.dataset.pos});
      thumbsEl.querySelectorAll("button").forEach(function(x){x.setAttribute("aria-pressed",x===b)})});
  }

  // ---- cart page
  var cartEl=$("#cart");
  if(cartEl){
    var imgFor={classic:"images/classic.jpg?v=3",coffee:"images/coffee.jpg?v=3",chocolate:"images/chocolate.jpg?v=3"};
    var render=function(){
      var c=load(),box=$("#lines"),sum=$("#summary"),pr=promo();
      if(!c.length&&(promoOn&&S.salesOpen||pr&&pr.giveaway)){box.innerHTML='<div class="empty"><p class="lede">Your cart is empty.</p>'+(pr?'<p>Your free box is ready: choose its flavor and check out.</p>':'<p>You can still get a <strong>free box</strong>: enter code <strong class="code">SWISSGIFT</strong> in the order summary. No purchase needed.</p>')+'<div class="btn-row" style="justify-content:center"><a class="btn ghost" href="/shop">Shop PETITES</a></div></div>'}
      else if(!c.length){box.innerHTML='<div class="empty"><p class="lede">Your cart is empty.</p><div class="btn-row" style="justify-content:center"><a class="btn" href="/shop">Shop PETITES</a></div></div>';sum.hidden=true;return}
      sum.hidden=false;var sub=0;
      if(c.length)box.innerHTML=c.map(function(l,i){var s=size(l.size),f=flavor(l.flavor);if(!s||!f)return"";var up=unitPrice(l.size,l.flavor);sub+=up*l.qty;
        return '<div class="line"><img src="'+(imgFor[l.flavor]||"images/closeup.jpg")+'" alt=""><div><h3>'+esc(S.product.name)+' — '+esc(f.name)+'</h3><div class="meta">'+esc(s.label)+' · '+money(up)+' each</div><button class="rm" data-i="'+i+'">Remove</button></div><div class="qty" aria-label="Quantity"><button data-d="-1" data-i="'+i+'" aria-label="Decrease">−</button><input value="'+l.qty+'" readonly aria-label="Quantity"><button data-d="1" data-i="'+i+'" aria-label="Increase">+</button></div></div>'}).join("");
      $("#sub").textContent=money(sub);
      var n=boxes(c)+(pr&&pr.giveaway?1:0),ship=n?shipping(n):0,dv=delivery(),isLocal=dv.method==="local"&&localOk(dv.zip);
      if(isLocal)ship=0;
      $("#disc-dt").hidden=$("#disc").hidden=!pr;if(pr){var ff=flavor(pr.flavor)||flavors()[0];$("#disc-dt").textContent="+1 free box ("+ff.name+")";$("#disc").textContent="Free"}
      $("#ship").textContent=!n?"—":isLocal?"Free (local delivery)":ship==null?"Calculated at confirmation":ship===0?"Free":money(ship);
      renderDelivery();
      $("#total").textContent=ship==null?money(sub)+" + shipping":money(sub+ship);
      renderPromo();
      var hint=$("#ship-hint"),T=S.shippingTiers||[],fi=T.findIndex(function(t){return t.price===0});
      if(hint){var left=fi>0?T[fi-1].maxBoxes+1-n:0;
        hint.textContent=isLocal||!n?"":ship===0?"Your order ships free.":left>0?"Add "+left+" more box"+(left>1?"es":"")+" for free shipping.":"";}
    };
    cartEl.addEventListener("click",function(e){
      var t=e.target,i=t.dataset.i;if(i==null)return;var c=load();
      if(t.classList.contains("rm"))c.splice(i,1);else if(t.dataset.d){c[i].qty=Math.max(1,Math.min(20,c[i].qty+ +t.dataset.d))}
      save(c);render();
    });
    // ---- delivery method: USPS shipping or free local delivery (ZIP checked again by the worker)
    var DKEY="ms_delivery_v1",LD=S.localDelivery||{zips:[]};
    var delivery=function(){try{return JSON.parse(sessionStorage.getItem(DKEY))||{method:"ship"}}catch(e){return{method:"ship"}}};
    var setDelivery=function(d){try{sessionStorage.setItem(DKEY,JSON.stringify(d))}catch(e){}};
    // with the giveaway code, free local delivery covers only the giveaway ZIPs
    var localOk=function(z){z=String(z||"").trim();var p=promo();return LD.zips.indexOf(z)>=0&&!(p&&p.giveaway&&p.zips&&p.zips.indexOf(z)<0)};
    var dbox=$("#delivery"),zipIn=$("#zip"),zipMsg=$("#zip-msg");
    var renderDelivery=function(){
      if(!dbox)return;var d=delivery();if(!LD.zips.length){dbox.hidden=true;return}
      dbox.querySelector('input[value="'+(d.method==="local"?"local":"ship")+'"]').checked=true;
      $("#local-zip").hidden=d.method!=="local";
      if(d.method==="local"&&document.activeElement!==zipIn)zipIn.value=d.zip||"";
      zipMsg.textContent=d.method!=="local"?"":!d.zip?"Enter your ZIP code to check local delivery.":localOk(d.zip)?"Great, we deliver to your door for free.":LD.zips.indexOf(d.zip)>=0?"With the free-box code, free local delivery covers ZIP "+promo().zips.join(", ")+". Please choose shipping.":"Sorry, ZIP "+d.zip+" is outside our local area. Please choose shipping.";
    };
    if(dbox){
      dbox.addEventListener("change",function(e){if(e.target.name==="delivery"){var d=delivery();d.method=e.target.value;setDelivery(d);render();if(d.method==="local")zipIn.focus()}});
      zipIn.addEventListener("input",function(){var z=zipIn.value.replace(/\D/g,"").slice(0,5);zipIn.value=z;var d=delivery();d.zip=z;setDelivery(d);if(z.length===5||!z)render()});
    }
    // ---- free-box promo code (validated by the checkout worker, applied by Stripe)
    var PKEY="ms_promo_v1";
    var promo=function(){try{return JSON.parse(sessionStorage.getItem(PKEY))}catch(e){return null}};
    var setPromo=function(p){try{p?sessionStorage.setItem(PKEY,JSON.stringify(p)):sessionStorage.removeItem(PKEY)}catch(e){}};
    var pbox=$("#promo-box"),pin=$("#promo"),pmsg=$("#promo-msg"),papply=$("#promo-apply");
    var renderPromo=function(){
      if(!pbox||!S.checkoutEndpoint)return;pbox.hidden=false;var p=promo();
      pin.parentElement.hidden=!!p;
      var pick=$("#free-pick");pick.hidden=!p;
      if(p){
        var fl=$("#free-flavors");
        if(!fl.children.length)fl.innerHTML=flavors().map(function(f){return '<input type="radio" name="free-flavor" id="ff-'+f.id+'" value="'+f.id+'"><label for="ff-'+f.id+'">'+esc(f.name)+'</label>'}).join("");
        var cur=fl.querySelector('input[value="'+(p.flavor||flavors()[0].id)+'"]');if(cur)cur.checked=true;
        pmsg.innerHTML='Code <strong>'+esc(p.code)+'</strong> applied: '+(p.giveaway?'one box of 9 is free. Free local delivery in ZIP '+esc((p.zips||[]).join(", "))+'; elsewhere, shipping applies.':'we add one extra box for free. Shipping is based on your paid boxes.')+' <button class="rm" id="promo-rm" type="button">Remove</button>';
      }
    };
    if(pbox){
      var applyCode=function(){
        var code=pin.value.trim();if(!code){pmsg.textContent="Please enter your code.";return}
        papply.disabled=true;pmsg.textContent="Checking…";
        fetch(S.checkoutEndpoint,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({action:"check",code:code})})
          .then(function(r){return r.json()}).then(function(d){
            if(d&&d.ok){setPromo({code:d.code,label:d.label,flavor:flavors()[0].id,giveaway:!!d.giveaway,zips:d.zips||null});pin.value="";render()}
            else pmsg.textContent=(d&&d.error)||"This code is not valid or has already been used.";
          }).catch(function(){pmsg.textContent="We could not check this code. Please try again."})
          .then(function(){papply.disabled=false});
      };
      papply.addEventListener("click",applyCode);
      pin.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();applyCode()}});
      pbox.addEventListener("click",function(e){if(e.target.id==="promo-rm"){setPromo(null);pmsg.textContent="";render()}});
      pbox.addEventListener("change",function(e){if(e.target.name==="free-flavor"){var p=promo();if(p){p.flavor=e.target.value;setPromo(p);render()}}});
    }
    var btn=$("#checkout");btn.textContent=S.checkoutLabel;
    btn.addEventListener("click",function(){
      var m=$("#soon");
      if(!S.salesOpen||!S.checkoutEndpoint){m.classList.add("show");return}
      var label=btn.textContent;btn.disabled=true;btn.textContent="Redirecting to secure payment…";
      var fail=function(why){btn.disabled=false;btn.textContent=label;m.innerHTML='Sorry, we could not open the payment page. Please try again or <a href="/contact">contact us</a>.<br><small style="opacity:.7">'+esc(String(why||""))+'</small>';m.classList.add("show");if(window.console)console.error("Checkout failed:",why)};
      var pr=promo(),dv=delivery(),payload={items:load()};if(pr){payload.promo=pr.code;payload.freeFlavor=pr.flavor}
      if(!payload.items.length&&!(pr&&pr.giveaway)){btn.disabled=false;btn.textContent=label;pmsg.innerHTML=pr?"Please add at least one box to use this code.":"Please add a box from the shop first.";if(!pr)pin.focus();return}
      if(dv.method==="local"){if(!localOk(dv.zip)){btn.disabled=false;btn.textContent=label;render();zipIn.focus();return}payload.delivery={method:"local",zip:dv.zip}}
      fetch(S.checkoutEndpoint,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)})
        .then(function(r){return r.text().then(function(t){try{return JSON.parse(t)}catch(e){throw new Error("Unexpected reply from checkout ("+r.status+"): "+t.slice(0,80))}})})
        .then(function(d){
          if(d&&d.url){window.location.href=d.url;return}
          if(d&&d.deliveryInvalid){setDelivery({method:"ship"});render();btn.disabled=false;btn.textContent=label;m.textContent=d.error;m.classList.add("show");return}
          if(d&&d.promoInvalid){setPromo(null);render();btn.disabled=false;btn.textContent=label;pmsg.textContent=d.error;return}
          fail(d&&d.error)}).catch(function(e){fail(e&&e.message)});
    });
    render();
  }

  // ---- "#waitlist" links (top banner): bring the sign-up form into view once the page has laid out
  if(location.hash==="#waitlist"&&$("#waitlist")){
    var goWl=function(){var w=$("#waitlist");if(!w||!w.offsetParent)return;w.scrollIntoView({block:"center"});var i=w.querySelector('input[type=email]');if(i)try{i.focus({preventScroll:true})}catch(e){}};
    if(document.readyState==="complete")goWl();else window.addEventListener("load",goWl);
  }

  // ---- thank-you page (Stripe success redirect): empty the cart
  if($("#thanks")){save([]);try{sessionStorage.removeItem("ms_promo_v1")}catch(e){}}

  // ---- forms (contact + newsletter)
  document.querySelectorAll("form[data-form]").forEach(function(form){
    form.addEventListener("submit",function(e){
      e.preventDefault();
      var ok=form.parentElement.querySelector(".ok")||form.querySelector(".ok");
      if(form.dataset.form==="waitlist"){ // remember what they were interested in
        var it=form.querySelector('input[name=interest]');
        if(it){var fsel=$('input[name=flavor]:checked');var parts=load().map(function(l){var f=flavor(l.flavor);return l.qty+" x "+(f?f.name:l.flavor)});
          it.value=fsel?("Shop: "+flavor(fsel.value).name+" x "+(parseInt(($("#qty")||{}).value)||1)):(parts.join(", ")||"-")}
      }
      var data=new FormData(form),kind=form.dataset.form;
      var done=function(){form.reset();if(ok)ok.classList.add("show")};
      if(S.formEndpoint){
        fetch(S.formEndpoint,{method:"POST",body:data,headers:{Accept:"application/json"}}).then(function(r){if(r.ok)done();else alert("Something went wrong. Please email "+S.contactEmail)}).catch(function(){alert("Something went wrong. Please email "+S.contactEmail)});
      }else{
        var subj=kind==="contact"?(data.get("subject")||"Message from the website"):kind==="waitlist"?"Free box code request":"Newsletter sign-up";
        var body=kind==="contact"?"Name: "+data.get("name")+"\nEmail: "+data.get("email")+"\n\n"+data.get("message"):"Please add me to the Meringue Suisse list: "+data.get("email");
        window.location.href="mailto:"+S.contactEmail+"?subject="+encodeURIComponent(subj)+"&body="+encodeURIComponent(body);
        done();
      }
    });
  });
})();
