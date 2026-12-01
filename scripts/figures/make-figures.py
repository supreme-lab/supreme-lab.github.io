"""Generates animated SVG figures for publications before 2026 and records them in
src/content/publications.yaml (figure + figure_alt), without touching papers that already
have a figure. The 2026 figures are hand-built in make-2026-figures.py.

    python scripts/figures/make-figures.py            # write SVGs and update the YAML
    python scripts/figures/make-figures.py --svg-only # only write SVGs

To give a paper a different look, change its entry in SPECS below: pick a motif from
motifs.py and adjust the label, colors, client type, numbers or seed.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from motifs import *

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'public', 'images', 'publications')

S = {}
# ---- federated learning
S['puppala2025dynamicumap'] = (federated, dict(label='LLM-GUIDED DYNAMIC-UMAP · FED. GRAPHS', client='graph', mode='llm', server='Bayesian personal model', tag='CIKM 2025', seed=3, clients_label='each client learns on its own graph; LLM-guided embeddings align them'))
S['puppala2025vgmm'] = (federated, dict(label='VARIATIONAL GMM MANIFOLDS · PERSONALIZATION', client='phone', mode='clusters', server='mixture prior', seed=5, clients_label='each client gets its own component of a shared Gaussian mixture'))
S['puppala2025optimusq'] = (federated, dict(label='OPTIMUS-Q · ROBOTS IN NUCLEAR PLANTS', accent=A, client='robot', n=4, server='plant model', seed=2, clients_label='inspection robots learn together inside the plant'))
S['puppala2025contentadaptation'] = (recsys, dict(label='CONTENT ADAPTATION · MF + FEDERATED', accent=F, mode='matrix', fed=True))
S['puppala2024socfedgpt'] = (federated, dict(label='SOCFEDGPT · ADAPTIVE CONTENT FILTERING', client='user', mode='llm', server='federated GPT', tag='ASONAM 2024', seed=6, clients_label='filters adapt to each user without collecting their interactions'))
S['zaman2024pso'] = (federated, dict(label='PSO + KNOWLEDGE DISTILLATION', client='laptop', mode='swarm', server='student model', tag='COMPSAC 2024', seed=7, clients_label='fewer, smaller updates: swarm search plus distillation'))
S['puppala2024scale'] = (federated, dict(label='SCALE · CLUSTERED FL, HOMOGENEOUS', client='laptop', mode='clusters', server='hybrid aggregation', stat_=('~10×', 'less communication'), seed=8))
S['puppala2024scan'] = (federated, dict(label='SCAN · HEALTHCARE CHATBOT', accent=G, client='chat', n=4, mode='llm', server='federated GPT', tag='COMPSAC 2024', seed=9, clients_label='patients get personalized answers; their chats stay on the device'))
S['puppala2024safari'] = (federated, dict(label='SAFARI · CLUSTERED FL, HETEROGENEOUS', client='phone', n=6, mode='clusters', server='hybrid aggregation', stat_=('10×', 'less communication'), seed=10))
S['puppala2024genaiblockchain'] = (federated, dict(label='GENERATIVE AI + BLOCKCHAIN FL', accent=V, client='laptop', mode='chain', server='blockchain ledger', seed=11, clients_label='updates are logged on-chain; generative AI helps coordinate'))
S['puppala2024flash'] = (federated, dict(label='FLASH · FEDERATED LLMS WITH RAG', client='user', mode='rag', server='federated LLM', seed=12, clients_label='queries answered with retrieval, without centralizing user data'))
S['hossain2023flid'] = (federated, dict(label='FLID · ATTACKS ON FL IN CONNECTED VEHICLES', accent=C, client='car', mode='attack', server='global model', tag='DSC 2023', seed=13, clients_label='one vehicle sends a poisoned update; the defense filters it'))
S['hossain2023dpfl'] = (federated, dict(label='DP FEDERATED LEARNING · RETINOPATHY', accent=G, client='hospital', n=4, mode='dp', server='DR classifier', tag='ICAIC 2023', seed=14, clients_label='hospitals train together; noise protects every patient'))
S['hossain2023retinopathychapter'] = (medical, dict(label='DIABETIC RETINOPATHY · FEDERATED DL', mode='retina'))
S['puppala2022contrabandicmlant'] = (medical, dict(label='CONTRABAND IN BAGGAGE X-RAYS · FL', accent=F, mode='xray'))
S['talukder2022contraband'] = (federated, dict(label='FL CONTRABAND DETECTION · AIRPORTS', client='xray', n=4, server='shared detector', tag='CCSC 2022', seed=15, clients_label='airports share a detector, never their scans'))
S['talukder2022hierarchicalfl'] = (federated, dict(label='HIERARCHICAL FL · SELF-REGULATED CLUSTERS', client='phone', n=6, mode='hierarchy', server='global model', seed=16, clients_label='clients → edge aggregators → global model'))
# ---- social networks
S['alam2025cprs'] = (privacy_gauge, dict(label='COMPREHENSIVE PRIVACY RISK SCORE', stat_='Facebook and Koo data · Hypertext 2025'))
S['alam2025digitaldeviance'] = (textclass, dict(label='BENGALI HATE SPEECH · CODE-MIXED', texts=('tui ekta faltu lok', 'অসাধারণ খেলা হয়েছে', 'ei post ta bhalo'), labels=(('hate', C2), ('not hate', G)), model='LLM', stat_=('120K+', 'samples, incl. transliterated'), task='hate speech'))
S['alam2025beyondtransformers'] = (textclass, dict(label='EMOTION DETECTION · LLMS + ENC-DEC', texts=('আজ মনটা ভালো নেই', 'দারুণ খবর!', 'খুব রাগ হচ্ছে'), labels=(('sad', B), ('joy', Y), ('anger', C2)), model='LLM', task='emotion'))
S['hossain2025evolvex'] = (evolution, dict(label='EVOLVE-X · EMBEDDING FUSION + PROMPTS', model='LLM', seed=21))
S['hossain2024visualicwsm'] = (sentiment, dict(label='EMOTIONAL SENTIMENT DYNAMICS · ICWSM', emotions=('approval', 'toxicity', 'hate', 'threat'), seed=22))
S['hossain2024visualsnam'] = (sentiment, dict(label='SENTIMENT DYNAMICS · SNAM JOURNAL', emotions=('approval', 'toxicity', 'insult', 'relationship'), seed=23))
S['alam2024echochambers'] = (echo, dict(label='COMBATING ECHO CHAMBERS'))
S['hossain2024evolve'] = (evolution, dict(label='EVOLVE · USER + NETWORK DYNAMICS', model='GPT', seed=24))
S['alam2024camera'] = (sentiment, dict(label='CAMERA · CONTEXT-BASED EMOTION', emotions=('joy', 'anger', 'fear', 'sadness'), model='context model', seed=25))
S['alam2024socialguard'] = (textclass, dict(label='SOCIALGUARD · BANGLA GENDER ID', texts=('আমি আজ খুব খুশি', 'ভাই, খেলা দেখছো?', 'আপু, রেসিপি দাও'), task='gender identification'))
S['alam2024multimodal'] = (summarize, dict(label='MULTIMODAL POST SUMMARIZATION · GPT-4'))
S['hossain2024socialrec'] = (recsys, dict(label='SOCIALREC · ACTIVITY-WEIGHTED FEED', accent=C, mode='feed'))
S['alam2023zkp'] = (zkp, dict(label='ZERO-KNOWLEDGE IDENTITY · ASONAM 2023'))
S['hossain2023monitoring'] = (sentiment, dict(label='MONITORING EMOTIONAL SENTIMENT', emotions=('positive', 'negative', 'toxic', 'neutral'), seed=26))
S['ahmed2023bangla'] = (textclass, dict(label='IDENTITY DECEPTION · BANGLA TEXT', texts=('কেমন আছেন সবাই?', 'আমি মেয়ে, বিশ্বাস করো', 'নতুন আইডি খুললাম'), labels=(('claimed: female', V), ('predicted: male', B)), task='gender vs. claimed identity'))
S['ahmed2024identitymisrepresentation'] = (textclass, dict(label='IDENTITY MISREPRESENTATION · ICWSM', texts=('ভালো থেকো সবাই', 'আজকের ম্যাচটা দারুণ', 'ছবিটা কেমন হলো?'), labels=(('female', V), ('male', B), ('mismatch ⚠', C2)), task='gender recognition'))
S['talukder2023friendabusechapter'] = (friend_graph, dict(label='AI DEFENSES AGAINST ABUSIVE FRIENDS', seed=31))
S['talukder2023friendlock'] = (friend_graph, dict(label='FRIENDLOCK · SOCKPUPPET INVITATIONS', mode='sockpuppet', seed=32))
S['talukder2022sockpuppet'] = (friend_graph, dict(label='SOCKPUPPET FRIEND INVITATIONS · SAC', mode='sockpuppet', seed=33))
S['talukder2020tsc'] = (friend_graph, dict(label='FRIEND ABUSE PERCEPTION · 263 USERS', seed=34, stat_=('263', 'participants'), actions=('restrict', 'unfollow', 'unfriend')))
S['talukder2019abusniffccsc'] = (friend_graph, dict(label='ABUSNIFF · AUTOMATED ABUSE DETECTION', seed=35))
S['talukder2018abusniff'] = (friend_graph, dict(label='ABUSNIFF · ICWSM 2018', seed=36, actions=('restrict', 'unfollow', 'unfriend')))
S['talukder2017websci'] = (friend_graph, dict(label='WHEN FRIEND BECOMES ABUSER', seed=37, actions=('stalking', 'cyberbullying', 'identity theft')))
# ---- critical infrastructure
S['talukder2023zerotrust'] = (plant, dict(label='AI-POWERED ZERO TRUST · NUCLEAR PLANTS', mode='zerotrust'))
S['gupta2023adversarialnpp'] = (plant, dict(label='ADVERSARIAL AI · PLANT DIGITIZATION', mode='adversarial'))
S['siddique2023ics'] = (plant, dict(label='COMPUTATIONAL INTELLIGENCE IN ICS', accent=B, mode='ics'))
S['bhowmik2023nuclearintegrated'] = (plant, dict(label='NUCLEAR-INTEGRATED ENERGY UNITS', mode='energy'))
S['alam2023blockchainrobotics'] = (chain, dict(label='BLOCKCHAIN VS SPOOFING · IOT ROBOTS', accent=A, actors=('robot', 'robot network'), actor_icon='robot'))
# ---- blockchain / e-gov
S['talukder2023egov'] = (chain, dict(label='BLOCKCHAIN E-GOVERNMENT SERVICES', actors=('citizen', 'government service')))
S['islam2024contractagriculture'] = (chain, dict(label='SMART CONTRACTS · CONTRACT FARMING', accent=G, actors=('farmer', 'buyer')))
S['shahid2022locationprivacy'] = (chain, dict(label='LOCATION PRIVACY · BLOCKCHAIN MOBILE IOT', accent=B, actors=('IoT device', 'service'), extra=f'<text x="240" y="264" text-anchor="middle" class="lbl" style="fill:{F}">location obfuscated before it is written</text>', actor_icon='sensor'))
S['talukder2021powml'] = (chain, dict(label='ML-ENHANCED PROOF OF WORK', accent=O, mode='pow', actors=('ML predicts useful work', 'useful result')))
S['talukder2021smartgencon'] = (chain, dict(label='TEMPLATE FOR ALTERNATIVE PROOF OF WORK', accent=Y, mode='pow', actors=('template', 'alternative PoW')))
S['vaughn2020usefulpow'] = (chain, dict(label='A TEMPLATE FOR USEFUL PROOF OF WORK', accent=G, mode='pow', actors=('work does science', 'useful PoW')))
S['talukder2014landmanagement'] = (records, dict(label='DIGITAL LAND MANAGEMENT · BANGLADESH', mode='land'))
S['talukder2014egovernment'] = (records, dict(label='UNIQUE-ID E-GOVERNMENT · BANGLADESH', accent=B, mode='egov'))
# ---- medical imaging and health
S['jahangir2023imaginginformatics'] = (medical, dict(label='MEDICAL IMAGING INFORMATICS', mode='informatics'))
S['biswas2023activelearning'] = (medical, dict(label='ACTIVE LEARNING ON MEDICAL IMAGES', mode='active'))
S['biswas2023gan'] = (medical, dict(label='GANS FOR DATA AUGMENTATION', accent=V, mode='gan'))
S['sarker2023casestudies'] = (medical, dict(label='CASE STUDIES · X-RAY, MRI, NUCLEAR', mode='modalities'))
S['jidney2023automl'] = (medical, dict(label='AUTOML FOR MEDICAL IMAGING', accent=Y, mode='automl'))
S['islam2023modalities'] = (medical, dict(label='MEDICAL IMAGING MODALITIES', accent=B, mode='modalities'))
S['bhuiyan2023onlinelearning'] = (medical, dict(label='ONLINE LEARNING · X-RAY, CT, MRI', mode='online'))
S['talukder2021gpumrichapter'] = (medical, dict(label='GPU SEGMENTATION · BRAIN MRI', mode='segment'))
S['talukder2021braintumor'] = (medical, dict(label='BRAIN TUMOR MRI · GPU SEGMENTATION', accent=C, mode='segment'))
S['puppala2023lead'] = (zipmap, dict(label='LEAD TOXICITY · ML + SENTIMENT', sentiment_=True))
S['talukder2022leadpoisoning'] = (zipmap, dict(label='CHILDHOOD + PREGNANCY LEAD POISONING', extra_label='predicted lead-poisoning risk'))
S['hossen2022aipsych'] = (device, dict(label='AIPSYCH · AN ARTIFICIAL PSYCHIATRIST', accent=V, mode='aipsych'))
S['talukder2022covfilter'] = (device, dict(label='COVFILTER · LOW-COST COVID-19 DEVICE', mode='covfilter'))
S['talukder2017usensewer'] = (device, dict(label='USENSEWER · AUTOMATED SEWERAGE', accent=B, mode='sewer'))
S['shonchoy2021reopening'] = (reopening, dict(label='SAFE REOPENING INDEX · SCI. REPORTS', stat_=('24', 'countries analysed')))
S['shonchoy2020ghc'] = (reopening, dict(label='LARGE-SCALE REOPENING · INDEX', accent=Y))
# ---- privacy
S['shahid2023personalitychapter'] = (handwriting, dict(label='PERSONALITY ATTACK DEFENSE · LDP', mode='defend'))
S['talukder2023personalitytops'] = (handwriting, dict(label='PERSONALITY PREDICTION ATTACK · TOPS', accent=V, mode='defend'))
S['talukder2021ldphandwriting'] = (handwriting, dict(label='LOCAL DP IN HANDWRITING RECOGNITION', mode='eval'))
S['shahid2021asyuhandwriting'] = (handwriting, dict(label='HANDWRITING MODELS UNDER LOCAL DP', accent=F, mode='eval', eps=(0.1, 0.5, 1, 2, 5)))
S['shahid2021lrnb'] = (dphealth, dict(label='PRIVATE LR + NAIVE BAYES · HEALTHCARE'))
S['shahid2021asyuhealthcare'] = (dphealth, dict(label='DIFFERENTIALLY PRIVATE ML · HEALTHCARE', models=('Random forest', 'Neural network')))
S['shahid2021activity'] = (activity, dict(label='PRIVACY-PRESERVING ACTIVITY RECOGNITION'))
S['talukder2020privacytradeoff'] = (tradeoff, dict(label='GIVING UP PRIVACY FOR SECURITY'))
S['talukder2020epidemic'] = (tradeoff, dict(label='PRIVACY TRADE-OFF IN AN EPIDEMIC', accent=B, right='containment', items=('location', 'contacts', 'symptoms')))
# ---- security
S['hasan2024threatintel'] = (malware, dict(label='LLM THREAT INTELLIGENCE AT THE EDGE', accent=V, mode='edge'))
S['talukder2020malwaresurvey'] = (malware, dict(label='MALWARE DETECTION + ANALYSIS TOOLS'))
S['talukder2020malwaretools'] = (malware, dict(label='MALWARE TOOLS AND TECHNIQUES', accent=O))
S['talukder2020healthcaremobile'] = (mhealth, dict(label='MOBILE TECH IN HEALTH CARE · VULNS'))
S['talukder2018mobilehealthcare'] = (mhealth, dict(label='MOBILE HEALTHCARE · COUNTERMEASURES', accent=B))
S['talukder2017mobileip'] = (mobileip, dict(label='MOBILE IP · STOCHASTIC GAME PETRI NET', mode='petri'))
S['talukder2014ipmobility'] = (mobileip, dict(label='IP MOBILITY SECURITY + PROTECTION', mode='handover'))
S['talukder2013petrigame'] = (mobileip, dict(label='IP MOBILITY · PETRI GAME NET', accent=V, mode='petri'))


def main(svg_only=False):
    os.makedirs(OUT, exist_ok=True)
    alts = {}
    for pid, (fn, kw) in S.items():
        svg, alt = fn(**kw)
        with open(os.path.join(OUT, f'{pid}.svg'), 'w', encoding='utf8', newline='\n') as f:
            f.write(svg)
        alts[pid] = alt
    print(f'wrote {len(alts)} figures')
    if svg_only:
        return
    path = os.path.join(ROOT, 'src', 'content', 'publications.yaml')
    lines = open(path, encoding='utf8').read().split('\n')
    has = set()
    cur = None
    for ln in lines:
        m = re.match(r'- id: (\S+)', ln)
        if m: cur = m.group(1)
        if cur and re.match(r'\s+figure: ', ln): has.add(cur)
    out = []; cur = None; added = 0
    for ln in lines:
        m = re.match(r'- id: (\S+)', ln)
        if m: cur = m.group(1)
        out.append(ln)
        m = re.match(r'(\s+)themes: ', ln)
        if m and cur in alts and cur not in has:
            out.append(f'{m.group(1)}figure: {cur}.svg')
            out.append(f'{m.group(1)}figure_alt: "{alts[cur]}"')
            added += 1
    open(path, 'w', encoding='utf8', newline='\n').write('\n'.join(out))
    print(f'added figure fields to {added} publications')


if __name__ == '__main__':
    main('--svg-only' in sys.argv)
