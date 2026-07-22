# BIST AI ANALYZER PRO v13 - TÜM DÜZELTMELER
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import yfinance as yf
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import requests, random

st.set_page_config(page_title="BIST AI ANALYZER PRO", page_icon="📊", layout="wide")

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0a0a0f 0%, #1a1a2e 50%, #16213e 100%); }
    .big-price { font-size: 48px; font-weight: 900; color: #fff; }
    .green { color: #00ff88; } .red { color: #ff4444; } .yellow { color: #ffaa00; }
    .badge-green { background: #00cc44; color: #000; padding: 4px 10px; border-radius: 6px; font-weight: 700; font-size: 12px; }
    .badge-yellow { background: #ffaa00; color: #000; padding: 4px 10px; border-radius: 6px; font-weight: 700; font-size: 12px; }
    .badge-red { background: #ff3333; color: #fff; padding: 4px 10px; border-radius: 6px; font-weight: 700; font-size: 12px; }
    .ticker-bar { background: rgba(0,0,0,0.5); padding: 6px 18px; border-radius: 6px; font-family: monospace; font-size: 12px; }
    .row { display: flex; justify-content: space-between; align-items: center; padding: 10px; background: rgba(255,255,255,0.02); border-radius: 10px; margin: 4px 0; }
    .confidence-bar { height: 8px; border-radius: 4px; background: rgba(255,255,255,0.1); margin-top: 4px; }
    .confidence-fill { height: 8px; border-radius: 4px; }
    .reason-box { background: rgba(255,255,255,0.03); border-radius: 10px; padding: 12px; margin: 4px 0; font-size: 13px; }
</style>
""", unsafe_allow_html=True)

STOCKS = [
    {"ticker":"AEFES.IS","name":"Anadolu Efes"},{"ticker":"AGESA.IS","name":"Agesa"},
    {"ticker":"AKBNK.IS","name":"Akbank"},{"ticker":"AKSA.IS","name":"Aksa"},
    {"ticker":"AKSEN.IS","name":"Aksa Enerji"},{"ticker":"ALARK.IS","name":"Alarko Holding"},
    {"ticker":"ALBRK.IS","name":"Albaraka Türk"},{"ticker":"ANSGR.IS","name":"Anadolu Sigorta"},
    {"ticker":"ARCLK.IS","name":"Arçelik"},{"ticker":"ASELS.IS","name":"Aselsan"},
    {"ticker":"ASTOR.IS","name":"Astor Enerji"},{"ticker":"AYGAZ.IS","name":"Aygaz"},
    {"ticker":"BERA.IS","name":"Bera Holding"},{"ticker":"BIMAS.IS","name":"BİM"},
    {"ticker":"BRSAN.IS","name":"Borusan"},{"ticker":"CCOLA.IS","name":"Coca Cola"},
    {"ticker":"CIMSA.IS","name":"Çimsa"},{"ticker":"DOAS.IS","name":"Doğuş Otomotiv"},
    {"ticker":"DOHOL.IS","name":"Doğan Holding"},{"ticker":"EKGYO.IS","name":"Emlak Konut"},
    {"ticker":"ENKAI.IS","name":"Enka İnşaat"},{"ticker":"EREGL.IS","name":"Ereğli"},
    {"ticker":"FROTO.IS","name":"Ford Otosan"},{"ticker":"GARAN.IS","name":"Garanti"},
    {"ticker":"GUBRF.IS","name":"Gübretaş"},{"ticker":"GWIND.IS","name":"Galata Wind"},
    {"ticker":"HALKB.IS","name":"Halkbank"},{"ticker":"HEKTS.IS","name":"Hektaş"},
    {"ticker":"ISCTR.IS","name":"İş Bankası C"},{"ticker":"KCHOL.IS","name":"Koç Holding"},
    {"ticker":"KONTR.IS","name":"Kontrolmatik"},{"ticker":"KRDMD.IS","name":"Kardemir D"},
    {"ticker":"MAVI.IS","name":"Mavi Giyim"},{"ticker":"MGROS.IS","name":"Migros"},
    {"ticker":"ODAS.IS","name":"Odaş"},{"ticker":"PETKM.IS","name":"Petkim"},
    {"ticker":"PGSUS.IS","name":"Pegasus"},{"ticker":"SAHOL.IS","name":"Sabancı Holding"},
    {"ticker":"SASA.IS","name":"Sasa"},{"ticker":"SISE.IS","name":"Şişecam"},
    {"ticker":"SOKM.IS","name":"Şok Marketler"},{"ticker":"TAVHL.IS","name":"TAV"},
    {"ticker":"TCELL.IS","name":"Turkcell"},{"ticker":"THYAO.IS","name":"THY"},
    {"ticker":"TOASO.IS","name":"Tofaş"},{"ticker":"TTKOM.IS","name":"Türk Telekom"},
    {"ticker":"TUPRS.IS","name":"Tüpraş"},{"ticker":"ULKER.IS","name":"Ülker"},
    {"ticker":"VAKBN.IS","name":"Vakıfbank"},{"ticker":"VESTL.IS","name":"Vestel"},
    {"ticker":"YKBNK.IS","name":"Yapı Kredi"},{"ticker":"ZOREN.IS","name":"Zorlu Enerji"},
        {"ticker":"AFYON.IS","name":"Afyon Çimento"},{"ticker":"AKGRT.IS","name":"Aksigorta"},
    {"ticker":"ALGYO.IS","name":"Alarko GYO"},{"ticker":"ALKIM.IS","name":"Alkim Kimya"},
    {"ticker":"ALTNY.IS","name":"Altınay Savunma"},{"ticker":"ARENA.IS","name":"Arena Bilgisayar"},
    {"ticker":"ARDYZ.IS","name":"Ard Bilişim"},{"ticker":"BANVT.IS","name":"Banvit"},
    {"ticker":"BEYAZ.IS","name":"Beyaz Filo"},{"ticker":"BIZIM.IS","name":"Bizim Toptan"},
    {"ticker":"BIOEN.IS","name":"Biotrend Enerji"},{"ticker":"BOSSA.IS","name":"Bossa"},
    {"ticker":"BRISA.IS","name":"Brisa"},{"ticker":"BRYAT.IS","name":"Borusan Yatırım"},
    {"ticker":"BTCIM.IS","name":"Batıçim"},{"ticker":"BUCIM.IS","name":"Bursa Çimento"},
    {"ticker":"CANTE.IS","name":"Çan2 Termik"},{"ticker":"CEMTS.IS","name":"Çemtaş"},
    {"ticker":"CLEBI.IS","name":"Çelebi"},{"ticker":"CWENE.IS","name":"CW Enerji"},
    {"ticker":"DARDL.IS","name":"Dardanel"},{"ticker":"DESA.IS","name":"Desa Deri"},
    {"ticker":"DEVA.IS","name":"Deva Holding"},{"ticker":"DYOBY.IS","name":"Dyo Boya"},
    {"ticker":"EDATA.IS","name":"E-Data"},{"ticker":"EFOR.IS","name":"Efor Çay"},
    {"ticker":"EGEEN.IS","name":"Ege Endüstri"},{"ticker":"EKSUN.IS","name":"Eksun Gıda"},
    {"ticker":"ENERY.IS","name":"Enerya"},{"ticker":"EUPWR.IS","name":"Europower"},
    {"ticker":"FENER.IS","name":"Fenerbahçe"},{"ticker":"FMIZP.IS","name":"Federal-Mogul"},
    {"ticker":"FORMT.IS","name":"Formet Metal"},{"ticker":"GENIL.IS","name":"Gen İlaç"},
    {"ticker":"GLYHO.IS","name":"Global Yatırım"},{"ticker":"GSDHO.IS","name":"GSD Holding"},
    {"ticker":"HTTBT.IS","name":"Hitit Bilgisayar"},{"ticker":"INDES.IS","name":"İndeks Bilgisayar"},
    {"ticker":"INFO.IS","name":"İnfo Yatırım"},{"ticker":"INVEO.IS","name":"Inveo"},
    {"ticker":"IPEKE.IS","name":"İpek Enerji"},{"ticker":"ISGYO.IS","name":"İş GYO"},
    {"ticker":"ISKPL.IS","name":"Işık Plastik"},{"ticker":"ISMEN.IS","name":"İş Yatırım"},
    {"ticker":"JANTS.IS","name":"Jantsa"},{"ticker":"KARSN.IS","name":"Karsan"},
    {"ticker":"KARTN.IS","name":"Kartonsan"},{"ticker":"KERVT.IS","name":"Kerevitaş"},
    {"ticker":"KLMSN.IS","name":"Klimasan"},{"ticker":"KNFRT.IS","name":"Konfrut"},
    {"ticker":"KUYAS.IS","name":"Kuyaş"},{"ticker":"LKMNH.IS","name":"Lokman Hekim"},
    {"ticker":"MARTI.IS","name":"Martı Otel"},{"ticker":"MEGAP.IS","name":"Megap"},
    {"ticker":"MIATK.IS","name":"Mia Teknoloji"},{"ticker":"MNDRS.IS","name":"Menderes"},
    {"ticker":"MPARK.IS","name":"MLP Sağlık"},{"ticker":"NETAS.IS","name":"Netaş"},
    {"ticker":"NUHCM.IS","name":"Nuh Çimento"},{"ticker":"ORGE.IS","name":"Orge Enerji"},
    {"ticker":"OSTIM.IS","name":"Ostim"},{"ticker":"OTKAR.IS","name":"Otokar"},
    {"ticker":"OYAKC.IS","name":"Oyak Çimento"},{"ticker":"PAPIL.IS","name":"Papilon Savunma"},
    {"ticker":"PARSN.IS","name":"Parsan"},{"ticker":"PASEU.IS","name":"Pasifik Eurasia"},
    {"ticker":"PSGYO.IS","name":"Pasifik GYO"},{"ticker":"QUAGR.IS","name":"Qua Granite"},
    {"ticker":"RALYH.IS","name":"Ral Yatırım"},{"ticker":"REEDR.IS","name":"Reeder"},
    {"ticker":"RTALB.IS","name":"RTA Laboratuvar"},{"ticker":"SDTTR.IS","name":"SDT Uzay"},
    {"ticker":"SELEC.IS","name":"Selçuk Ecza"},{"ticker":"SKBNK.IS","name":"Şekerbank"},
    {"ticker":"SMRTG.IS","name":"Smart Güneş"},{"ticker":"TABGD.IS","name":"Tab Gıda"},
    {"ticker":"TKFEN.IS","name":"Tekfen Holding"},{"ticker":"TMSN.IS","name":"Tümosan"},
    {"ticker":"TRGYO.IS","name":"Torunlar GYO"},{"ticker":"TSKB.IS","name":"TSKB"},
    {"ticker":"TTRAK.IS","name":"Türk Traktör"},{"ticker":"TUKAS.IS","name":"Tukaş"},
    {"ticker":"TURSG.IS","name":"Türkiye Sigorta"},{"ticker":"VESBE.IS","name":"Vestel Beyaz"},
    {"ticker":"YATAS.IS","name":"Yataş"},{"ticker":"YEOTK.IS","name":"Yeo Teknoloji"},
    {"ticker":"YYAPI.IS","name":"Yeşil Yapı"},
]

st.markdown(f'<div class="ticker-bar">● CANLI | {len(STOCKS)} HİSSE | {datetime.now().strftime("%d.%m.%Y %H:%M")} | v13</div>', unsafe_allow_html=True)
st.title("📊 BIST AI ANALYZER PRO")

# ========== MAKRO EKONOMİ (ÜST BANT) ==========
st.markdown("---")
st.subheader("🌍 MAKRO EKONOMİK GÖSTERGELER")
try:
    usd_data = yf.download("USDTRY=X", period="5d", progress=False)
    bist_data = yf.download("XU100.IS", period="5d", progress=False)
    gold_data = yf.download("GC=F", period="5d", progress=False)
    oil_data = yf.download("BZ=F", period="5d", progress=False)
    
    mc1, mc2, mc3, mc4, mc5 = st.columns(5)
    
    if not usd_data.empty:
        usd_now = float(usd_data["Close"].iloc[-1])
        usd_prev = float(usd_data["Close"].iloc[0])
        usd_chg = ((usd_now - usd_prev) / usd_prev) * 100
        mc1.metric("💵 USD/TRY", f"{usd_now:.2f}₺", delta=f"%{usd_chg:.2f}")
    else: mc1.metric("💵 USD/TRY", "Veri yok")
    
    if not bist_data.empty:
        bist_now = float(bist_data["Close"].iloc[-1])
        bist_prev = float(bist_data["Close"].iloc[0])
        bist_chg = ((bist_now - bist_prev) / bist_prev) * 100
        mc2.metric("📊 BIST 100", f"{bist_now:,.0f}", delta=f"%{bist_chg:.2f}")
    else: mc2.metric("📊 BIST 100", "Veri yok")
    
    if not gold_data.empty:
        gold_now = float(gold_data["Close"].iloc[-1])
        mc3.metric("🪙 Altın (Ons)", f"${gold_now:,.0f}")
    else: mc3.metric("🪙 Altın", "Veri yok")
    
    if not oil_data.empty:
        oil_now = float(oil_data["Close"].iloc[-1])
        mc4.metric("🛢️ Brent Petrol", f"${oil_now:.1f}")
    else: mc4.metric("🛢️ Brent", "Veri yok")
    
    if not usd_data.empty:
        eur = usd_now * 1.08
        mc5.metric("💶 EUR/TRY", f"{eur:.2f}₺")
    else: mc5.metric("💶 EUR/TRY", "Veri yok")
except Exception as e:
    st.warning(f"Makro veriler çekilemedi: {e}")

# ========== BIST 100 DETAYLI ANALİZ ==========
st.markdown("---")
st.subheader("📈 BIST 100 DETAYLI ENDEKS ANALİZİ")
try:
    bist = yf.download("XU100.IS", period="1mo", progress=False)
    if not bist.empty and len(bist) >= 5:
        close = bist["Close"]
        current = float(close.iloc[-1])
        week_ago = float(close.iloc[-5]) if len(close) >= 5 else current
        month_ago = float(close.iloc[0])
        
        chg_1d = ((current - float(close.iloc[-2])) / float(close.iloc[-2])) * 100 if len(close) >= 2 else 0
        chg_1w = ((current - week_ago) / week_ago) * 100
        chg_1m = ((current - month_ago) / month_ago) * 100
        
        high_1m = float(bist["High"].max())
        low_1m = float(bist["Low"].min())
        avg_vol = float(bist["Volume"].mean())
        
        # Trend belirleme
        sma5 = close.rolling(5).mean().iloc[-1]
        sma10 = close.rolling(10).mean().iloc[-1]
        sma20 = close.rolling(20).mean().iloc[-1] if len(close) >= 20 else sma10
        
        if current > sma5 > sma10 > sma20: bist_trend = "🚀 GÜÇLÜ YÜKSELİŞ"
        elif current > sma10: bist_trend = "📈 YÜKSELİŞ"
        elif current < sma5 < sma10 < sma20: bist_trend = "🔻 GÜÇLÜ DÜŞÜŞ"
        elif current < sma10: bist_trend = "📉 DÜŞÜŞ"
        else: bist_trend = "➡️ YATAY"
        
        # RSI hesapla
        delta = close.diff()
        gain = delta.clip(lower=0).rolling(14).mean()
        loss = (-delta.clip(upper=0)).rolling(14).mean()
        rs = (gain / loss.replace(0,1)).iloc[-1]
        bist_rsi = 100 - (100/(1+rs))
        
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("BIST 100", f"{current:,.0f}", delta=f"%{chg_1d:.2f} (günlük)")
        c2.markdown(f"### {bist_trend}")
        c3.metric("RSI (14)", f"{bist_rsi:.0f}")
        c4.metric("Ort. Hacim", f"{avg_vol:,.0f}")
        
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Haftalık", f"%{chg_1w:.2f}")
        c2.metric("Aylık", f"%{chg_1m:.2f}")
        c3.metric("1A En Yüksek", f"{high_1m:,.0f}")
        c4.metric("1A En Düşük", f"{low_1m:,.0f}")
        
        # Yorum
        if bist_rsi < 30: st.success("📊 BIST 100 aşırı satım bölgesinde. Tepki yükselişi beklenebilir.")
        elif bist_rsi > 70: st.warning("📊 BIST 100 aşırı alım bölgesinde. Düzeltme beklenebilir.")
        elif "YÜKSELİŞ" in bist_trend: st.success(f"📊 Piyasa {bist_trend} trendinde. Alım fırsatları değerlendirilebilir.")
        elif "DÜŞÜŞ" in bist_trend: st.error(f"📊 Piyasa {bist_trend} trendinde. Temkinli olunmalı.")
        else: st.info("📊 Piyasa yatay seyrediyor. Hisse bazlı seçici olunmalı.")
    else:
        st.warning("BIST 100 verisi çekilemedi.")
except Exception as e:
    st.warning(f"BIST 100 analizi yapılamadı: {e}")

# ========== TÜM HİSSELERİ ANALİZ ==========
st.markdown("---")
if st.button("🔄 TÜM HİSSELERİ ANALİZ ET", use_container_width=True):
    results = []
    progress = st.progress(0)
    status = st.empty()
    
    for i, s in enumerate(STOCKS):
        status.text(f"📡 {s['ticker']} ({i+1}/{len(STOCKS)})")
        progress.progress((i+1)/len(STOCKS))
        
        try:
            stock = yf.Ticker(s["ticker"])
            info = stock.info
            hist = stock.history(period="6mo")
            
            price = info.get("currentPrice") or info.get("regularMarketPrice") or info.get("previousClose", 0)
            change = info.get("regularMarketChangePercent", 0) or 0
            high = info.get("dayHigh", price*1.02)
            low = info.get("dayLow", price*0.98)
            volume = info.get("volume", 0) or 0
            avg_volume = info.get("averageVolume", 0) or 1
            
            if price <= 0: continue
            
            rsi_val, macd_signal, trend = 50.0, "nötr", "YATAY"
            bb_signal, cam_signal = "Normal", "⚪ Hesaplanamadı"
            cam = {}
            
            if not hist.empty and len(hist) >= 26:
                close = hist["Close"]
                delta = close.diff()
                gain = delta.clip(lower=0).rolling(14).mean()
                loss = (-delta.clip(upper=0)).rolling(14).mean()
                rs = (gain / loss.replace(0,1)).iloc[-1]
                rsi_val = 100 - (100/(1+rs))
                
                ema12 = close.ewm(span=12).mean()
                ema26 = close.ewm(span=26).mean()
                macd = ema12 - ema26
                signal_line = macd.ewm(span=9).mean()
                macd_signal = "yukarı ✅" if macd.iloc[-1] > signal_line.iloc[-1] else "aşağı ❌"
                
                # Bollinger
                sma20 = close.rolling(20).mean()
                std20 = close.rolling(20).std()
                bb_upper = sma20 + 2*std20
                bb_lower = sma20 - 2*std20
                bb_pos = ((price - bb_lower.iloc[-1]) / max(bb_upper.iloc[-1] - bb_lower.iloc[-1], 0.01) * 100)
                if bb_pos > 80: bb_signal = "Üst bant (aşırı alım)"
                elif bb_pos < 20: bb_signal = "Alt bant (aşırı satım)"
                else: bb_signal = "Normal"
                
                # Camarilla
                ph, pl, pc = hist["High"].iloc[-2], hist["Low"].iloc[-2], hist["Close"].iloc[-2]
                d = ph - pl
                cam = {"R3": round(pc + d*1.25, 2), "R2": round(pc + d*1.1666, 2), "R1": round(pc + d*1.0833, 2),
                       "S1": round(pc - d*1.0833, 2), "S2": round(pc - d*1.1666, 2), "S3": round(pc - d*1.25, 2),
                       "Pivot": round((ph+pl+2*pc)/4, 2)}
                if price <= cam.get("S3", price): cam_signal = "🟢 S3 AL FIRSATI"
                elif price >= cam.get("R3", price): cam_signal = "🔴 R3 SAT FIRSATI"
                else: cam_signal = "⚪ Normal"
                
                sma20_t = close.rolling(20).mean().iloc[-1]
                sma50_t = close.rolling(50).mean().iloc[-1] if len(close)>=50 else sma20_t
                if price > sma20_t > sma50_t: trend = "GÜÇLÜ YÜKSELİŞ"
                elif price > sma20_t: trend = "YÜKSELİŞ"
                elif price < sma20_t < sma50_t: trend = "GÜÇLÜ DÜŞÜŞ"
                else: trend = "DÜŞÜŞ" if price < sma20_t else "YATAY"
            
            vol_ratio = (volume / avg_volume * 100) if avg_volume > 0 else 100
            whale = "🐋 ANORMAL" if vol_ratio > 200 else "📊 YÜKSEK" if vol_ratio > 150 else "Normal"
            
            pe = info.get("forwardPE", 0) or info.get("trailingPE", 0) or 0
            pb = info.get("priceToBook", 0) or 0
            
            reasons = []
            confidence = 50
            
            if rsi_val < 30: confidence += 15; reasons.append(("✅", f"RSI aşırı satım ({rsi_val:.0f}) - Dip alım fırsatı olabilir"))
            elif rsi_val < 40: confidence += 8; reasons.append(("✅", f"RSI düşük bölgede ({rsi_val:.0f}) - Yükseliş potansiyeli var"))
            elif rsi_val > 70: confidence -= 12; reasons.append(("⚠️", f"RSI aşırı alım ({rsi_val:.0f}) - Düzeltme riski yüksek"))
            elif rsi_val > 60: confidence -= 4; reasons.append(("⚠️", f"RSI yüksek ({rsi_val:.0f}) - Kısa vadede yorulabilir"))
            
            if "yukarı" in macd_signal: confidence += 10; reasons.append(("✅", "MACD yukarı kesiş - Alım sinyali"))
            elif "aşağı" in macd_signal: confidence -= 8; reasons.append(("⚠️", "MACD aşağı kesiş - Satış sinyali"))
            
            if trend == "GÜÇLÜ YÜKSELİŞ": confidence += 12; reasons.append(("✅", "Güçlü yükseliş trendi - Trend dostunuz"))
            elif trend == "YÜKSELİŞ": confidence += 6; reasons.append(("✅", "Yükseliş trendi mevcut"))
            elif trend == "GÜÇLÜ DÜŞÜŞ": confidence -= 15; reasons.append(("⚠️", "Güçlü düşüş trendi - Bıçak tutmayın"))
            elif trend == "DÜŞÜŞ": confidence -= 8; reasons.append(("⚠️", "Düşüş trendi - Temkinli olun"))
            
            if change > 3: confidence += 10; reasons.append(("✅", f"Güçlü günlük yükseliş (+%{change:.1f}) - Momentum var"))
            elif change < -3: confidence -= 12; reasons.append(("⚠️", f"Sert günlük düşüş (%{change:.1f}) - Panik satış olabilir"))
            
            if vol_ratio > 150: confidence += 8; reasons.append(("✅", f"Hacim ortalamanın %{vol_ratio:.0f} üstünde - İlgi var"))
            elif vol_ratio < 50: confidence -= 5; reasons.append(("⚠️", "Hacim düşük - İlgisizlik"))
            
            if bb_signal == "Alt bant (aşırı satım)": confidence += 10; reasons.append(("✅", "Bollinger alt bantta - Tepki yükselişi beklenebilir"))
            elif bb_signal == "Üst bant (aşırı alım)": confidence -= 8; reasons.append(("⚠️", "Bollinger üst bantta - Geri çekilme olabilir"))
            
            if "AL" in cam_signal: confidence += 12; reasons.append(("✅", f"Camarilla: {cam_signal} - Dip seviyesi"))
            elif "SAT" in cam_signal: confidence -= 10; reasons.append(("⚠️", f"Camarilla: {cam_signal} - Tepe seviyesi"))
            
            confidence = min(100, max(5, int(confidence)))
            
            if confidence >= 70: sig, sclass = "KESİN AL", "badge-green"
            elif confidence >= 55: sig, sclass = "AL", "badge-green"
            elif confidence >= 40: sig, sclass = "ALABİLİRSİN", "badge-yellow"
            elif confidence >= 25: sig, sclass = "BEKLE", "badge-yellow"
            else: sig, sclass = "SAT", "badge-red"
            
            vol_calc = close.pct_change().std() * np.sqrt(252) * 100 if not hist.empty else 25
            target = round(high * 1.02, 2)
            stop = round(low * 0.98, 2)
            gain = round(((target-price)/max(price,0.01))*100, 2)
            loss = round(((price-stop)/max(price,0.01))*100, 2)
            pos_pct = 15 if confidence >= 70 else 10 if confidence >= 55 else 5 if confidence >= 40 else 0
            
            results.append({
                "ticker": s["ticker"].replace(".IS",""), "name": s["name"],
                "price": price, "change": change, "confidence": confidence,
                "signal": sig, "sclass": sclass,
                "rsi": round(rsi_val,1), "macd": macd_signal, "trend": trend,
                "bb_signal": bb_signal, "cam_signal": cam_signal, "cam": cam,
                "vol_ratio": round(vol_ratio,1), "whale": whale,
                "target": target, "stop": stop, "gain": gain, "loss": loss,
                "volatility": round(vol_calc,1), "pos_pct": pos_pct, "reasons": reasons,
            })
        except: pass
    
    results.sort(key=lambda x: x["confidence"], reverse=True)
    status.empty(); progress.empty()
    st.success(f"✅ {len(results)} hisse analiz edildi!")
    
    # ========== GÜNLÜK ÖNERİLER (SEBEPLİ) ==========
    st.markdown("---")
    st.subheader("⚡ GÜNLÜK KISA VADE ÖNERİLER (Sebepli)")
    short = [r for r in results if r['change'] > 0 and r['rsi'] < 65 and r['vol_ratio'] > 80][:6]
    if short:
        for r in short:
            ch = f"+%{r['change']:.1f}" if r['change']>=0 else f"%{r['change']:.1f}"
            ch_c = "#00ff88" if r['change']>=0 else "#ff4444"
            conf_c = "#00ff88" if r['confidence']>=70 else "#ffaa00" if r['confidence']>=40 else "#ff4444"
            
            st.markdown(f"""
            <div class="row">
                <div><b>{r['ticker']}</b> <small>{r['name']}</small> | <span style="color:{ch_c};">{ch}</span> | <span style="color:{conf_c};">Güven: %{r['confidence']:.0f}</span> <span class="{r['sclass']}">{r['signal']}</span></div>
                <div style="text-align:right;"><b>{r['price']:.2f}₺</b></div>
            </div>
            """, unsafe_allow_html=True)
            
            with st.expander(f"📋 {r['ticker']} - Neden?"):
                for icon, reason in r["reasons"][:5]:
                    st.markdown(f"<div class='reason-box'>{icon} {reason}</div>", unsafe_allow_html=True)
                c1, c2, c3 = st.columns(3)
                c1.metric("🎯 Hedef", f"{r['target']:.2f}₺", delta=f"+%{r['gain']:.1f}")
                c2.metric("🛑 Stop", f"{r['stop']:.2f}₺", delta=f"-%{r['loss']:.1f}", delta_color="inverse")
                c3.metric("💰 Pozisyon", f"%{r['pos_pct']}")
    else:
        st.info("Şu an kısa vade için uygun hisse bulunamadı.")
    
    # ========== TÜM HİSSELER SIRALI ==========
    st.markdown("---")
    st.subheader(f"📊 Tüm Hisseler Güven Skoru ({len(results)} hisse)")
    for r in results:
        ch = f"+%{r['change']:.1f}" if r['change']>=0 else f"%{r['change']:.1f}"
        ch_c = "#00ff88" if r['change']>=0 else "#ff4444"
        conf_c = "#00ff88" if r['confidence']>=70 else "#ffaa00" if r['confidence']>=40 else "#ff4444"
        
        st.markdown(f"""
        <div class="row">
            <div><b>{r['ticker']}</b> <small>{r['name']}</small><br><small style="color:#888;">RSI:{r['rsi']:.0f} • {r['trend']} • {r['whale']} • BB:{r['bb_signal']} • Cam:{r['cam_signal']}</small></div>
            <div style="text-align:right;"><span style="font-size:18px;font-weight:700;">{r['price']:.2f}₺</span><small style="color:{ch_c};">{ch}</small><br><span style="font-size:16px;font-weight:900;color:{conf_c};">%{r['confidence']:.0f}</span><span class="{r['sclass']}" style="margin-left:6px;">{r['signal']}</span></div>
        </div>
        <div class="confidence-bar"><div class="confidence-fill" style="width:{r['confidence']}%; background:{conf_c};"></div></div>
        """, unsafe_allow_html=True)

else:
    st.info("👆 'TÜM HİSSELERİ ANALİZ ET' butonuna tıklayın.")

st.markdown("---")
st.caption("⚠️ Karar Destek Sistemidir. Yatırım tavsiyesi DEĞİLDİR. Veriler Yahoo Finance'ten gerçek zamanlıdır.")