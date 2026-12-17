from kitlib import *
V,L,CH,MW=C['violet'],C['lime'],C['char'],C['white']
css=f'''@font-face{{font-family:HG;font-weight:400;src:url(fonts/HostGrotesk-400.ttf)}}@font-face{{font-family:HG;font-weight:600;src:url(fonts/HostGrotesk-600.ttf)}}
@font-face{{font-family:HG;font-weight:700;src:url(fonts/HostGrotesk-700.ttf)}}@font-face{{font-family:HG;font-weight:800;src:url(fonts/HostGrotesk-800.ttf)}}
@page{{size:1920px 1080px;margin:0}}
*{{box-sizing:border-box}} body{{margin:0;font-family:HG,Helvetica,Arial,sans-serif;color:{CH}}}
.slide{{width:1920px;height:1080px;position:relative;padding:72px 90px;overflow:hidden;page-break-after:always;break-after:page}}
h1{{font-size:64px;font-weight:800;letter-spacing:-2px;margin:0;color:{V}}}
.lead{{font-size:24px;line-height:1.45;max-width:1300px;margin:14px 0 0;opacity:.8}}
.cap{{font-size:18px;line-height:1.45;margin:14px 0 0;max-width:760px}}
.foot{{position:absolute;left:90px;bottom:36px;font-size:15px;color:rgba(38,37,39,.5);letter-spacing:.3px}}
.center{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.covert{{position:absolute;left:90px;bottom:70px;color:{MW};font-size:40px;font-weight:800;letter-spacing:-1px;line-height:1.2}} .covert span{{font-size:20px;font-weight:400;opacity:.75;letter-spacing:0}}
.tile{{position:relative;display:flex;align-items:center;justify-content:center}} .tile img{{max-width:86%}}
.lab{{position:absolute;left:20px;bottom:16px;font-size:16px;font-weight:600}}
.wb{{box-shadow:inset 0 0 0 1px #e2e2e2}}
.anat>div{{position:relative;padding-left:70px;margin-bottom:30px;font-size:19px;line-height:1.45}} .anat b{{display:block;font-size:24px;margin-bottom:4px}}
.anat i{{position:absolute;left:0;top:2px;width:46px;height:46px;border-radius:10px}}
.famgrid{{display:grid;grid-template-columns:1.25fr 1fr 1fr;grid-template-rows:410px 370px;gap:24px;margin-top:40px}}
.fam{{background:#fff;padding:30px;display:flex;flex-direction:column}} .fam:first-child{{grid-row:span 1}}
.famimg{{flex:1;display:flex;align-items:center;justify-content:center;min-height:0}} .fam b{{font-size:22px;margin-top:10px}} .fam span{{font-size:16px;opacity:.65;margin-top:4px;line-height:1.4}}
.matrix{{display:grid;grid-template-columns:170px repeat(5,1fr);grid-template-rows:40px repeat(4,1fr);gap:12px;height:820px;margin-top:30px}}
.mh{{font-size:17px;font-weight:600;align-self:end;padding-left:4px}} .mr{{font-size:20px;font-weight:700;align-self:center}}
.mc{{display:flex;align-items:center;justify-content:center}}
.ladder{{display:flex;align-items:flex-end;gap:44px;padding:24px 36px 18px;margin-top:18px}} .lad{{display:flex;flex-direction:column;gap:12px;align-items:flex-start}} .lad span{{font-size:14px;font-weight:600}}
.xbox{{position:absolute;background:rgba(202,255,97,.85);color:{CH};font-weight:800;font-size:22px;display:flex;align-items:center;justify-content:center}}
table.spec{{border-collapse:collapse;font-size:21px;min-width:560px}} .spec th{{text-align:left;color:{V};padding:12px 18px 12px 0;border-bottom:2px solid {V}}} .spec td{{padding:14px 18px 14px 0;border-bottom:1px solid #e3e3e3}}
.row{{display:flex;gap:40px;align-items:flex-end;padding:26px 30px;background:#fff;margin-top:14px}} .sh{{font-size:22px}}
.dont{{background:#fafafa}} .dimg{{height:220px;display:flex;align-items:center;justify-content:center;overflow:hidden}} .dimg svg{{height:220px;width:100%}} .dont span{{display:block;padding:14px 18px;font-size:18px;font-weight:600;color:#C8102E}}
.sw b{{display:block;font-size:24px;margin:16px 0 8px}} .sw table{{font-size:16px;border-collapse:collapse;width:100%}} .sw td{{padding:5px 0;border-bottom:1px solid #eee;vertical-align:top}} .sw td:first-child{{width:90px;opacity:.55;font-weight:600}} .sw span{{display:block;font-size:16px;margin-top:10px;opacity:.7;line-height:1.4}}
'''
