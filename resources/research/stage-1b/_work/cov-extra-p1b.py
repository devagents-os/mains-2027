CONT = {
 "WEB-sci-madras-bar-2025": dict(title="Madras Bar Association v. Union of India, W.P.(C) 1018/2021, Supreme Court judgment 19-Nov-2025 (Tribunals Reforms Act 2021 struck down)", url="https://api.sci.gov.in/supremecourt/2021/20410/20410_2021_1_1502_66136_Judgement_19-Nov-2025.pdf", pages=137, est=False, access="free official PDF"),
 "WEB-bdpa-legislature-overruled-courts": dict(title="Cases where the legislature has overruled court judgments by legislative action (coaching note, 22-04-2025)", url="https://bdpa.cdn.betanet.in/bdpa/uploads/2025/04/22.04.2025-CASES-WHERE-THE-LEGISLATURE-HAS-OVERRULED-COURT.pdf", pages=6, est=False, access="free PDF"),
 "WEB-manupat-landmark-cases-sc": dict(title="Manupatra Academy - Landmark Cases of the Supreme Court (full judgments compilation)", url="https://manupatracademy.com/assets/pdf/foundation-resources/Landmark-Cases-SC.pdf", pages=6746, est=False, access="free PDF"),
 "WEB-cgvidhansabha-rules-ch21": dict(title="Chhattisgarh Vidhan Sabha Rules of Procedure, Chapter XXI Privileges (state assembly rules, MP-lineage)", url="https://cgvidhansabha.gov.in/english_new/rules_eng/chap-21.pdf", pages=2, est=False, access="free official PDF"),
 "WEB-mopr-devolution-index-2025": dict(title="MoPR Report on Status of Devolution to Panchayats (Devolution Index) 2025", url="https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/feb/doc2025213501601.pdf", pages=43, est=False, access="free official PDF"),
}
ADD = {}
M = "WEB-sci-madras-bar-2025"
ADD["P1-Q078"] = [
 dict(unit=M, g="C2", loc="api.sci.gov.in MBA 2025 judgment · PDF p.104 (quoting NHPC) and p.73 (Section 184(7))", snip="while it may be open to the legislature to alter the law retrospectively, so as to remove the basis of a judgment"),
 dict(unit=M, g="C2", loc="same · PDF p.73", snip="The only way the legislature could nullify the said decision of this Court is by curing the defect in Rule 4(2)."),
 dict(unit="WEB-bdpa-legislature-overruled-courts", g="C2", loc="bdpa PDF · table rows 2-4 (NHPC, Madras Bar 2021, Medical Council of India v Kerala)", snip="Simply setting at naught a decision of a court without removing the defects pointed out in the said decision, would sound the death knell for the rule of law.")]
ADD["P1-Q085"] = [
 dict(unit=M, g="C3", loc="MBA 2025 · PDF p.73 · Art 141 discussion", snip="The law declared by the Supreme Court is binding on all courts within the territory of India under Article 141"),
 dict(unit=M, g="C3", loc="MBA 2025 · PDF p.71", snip="A mandamus issued by this Court cannot be reversed by the legislature as it would amount to impermissible legislative override."),
 dict(unit="WEB-bdpa-legislature-overruled-courts", g="C3", loc="bdpa PDF · row 6 State of TN v State of Kerala (Mullaperiyar), State legislature override struck down", snip="The Rights of Tamil Nadu, crystallized in judgment dated 27-2-2006 could not be nullified by a legislation made by the Kerala State legislature.")]
ADD["P1-Q099"] = [
 dict(unit=M, g="C2", loc="MBA 2025 · PDF p.54 (quoting MBA-IV 2020 para 35/39)", snip="the short tenure of members increases interference by the executive jeopardizing the independence of the judiciary."),
 dict(unit="WEB-manupat-landmark-cases-sc", g="C2", loc="Manupat compendium · PDF p.3569 (Madras Bar Association v UoI, 2020)", snip="the short tenure of members increases interference by the executive jeopardizing the independence of judiciary.")]
ADD["P1-Q091"] = [
 dict(unit="WEB-manupat-landmark-cases-sc", g="C3", loc="Manupat compendium · quoted Raja Ram Pal holding in later case (Keisham Meghachandra-area text; Raja Ram Pal not a standalone case in the file)", snip="proceedings which may be tainted on account of substantive or gross irregularity or unconstitutionality are not protected from judicial scrutiny")]
ADD["P1-Q076"] = [
 dict(unit="WEB-cgvidhansabha-rules-ch21", g="C2", loc="cgvidhansabha.gov.in chap-21.pdf · Rule 171 Intimation to Speaker of arrest (state assembly rule; Chhattisgarh, MP-lineage rules)", snip="shall immediately intimate such fact to the Speaker indicating the reasons for the arrest, detention or conviction")]
ADD["P1-Q072"] = [
 dict(unit="WEB-mopr-devolution-index-2025", g="C3", loc="MoPR Devolution Index report · PDF p.25 (activity mapping para)", snip="the activity mapping and government order for most of the functions were completed")]
ADD["P1-Q086"] = [
 dict(unit="WEB-mopr-devolution-index-2025", g="C3", loc="MoPR Devolution Index report · PDF p.14 and framework (functions, finances, functionaries 3Fs)", snip="correlated transfer of functions, finances, and functionaries (3Fs)")]
