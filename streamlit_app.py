import streamlit as st
import requests, json, time
st.set_page_config(page_title='Multi-Agent Game Tester POC', layout='wide')
BACKEND = st.text_input('Backend URL', 'http://localhost:8000', key='backend_url')

st.title('Multi-Agent Game Tester — POC')
target_url = st.text_input('Target game URL', 'https://play.ezygamers.com/')
if st.button('Generate Plan'):
    with st.spinner('Calling planner...'):
        resp = requests.post(f"{BACKEND}/plan", json={'target_url': target_url} if False else {})
        # planner endpoint expects JSON body with 'target_url' as form param; we'll call as query style in backend
        # fallback: call with query param by sending as data (fastapi accepts)
        resp = requests.post(f"{BACKEND}/plan", params={'target_url': target_url})
        if resp.status_code == 200:
            data = resp.json()
            st.success(f"Generated {len(data.get('candidates',[]))} candidates")
            st.write(data['candidates'][:5])
            st.session_state['candidates'] = data['candidates']
        else:
            st.error(f"Planner error: {resp.text}")

if st.button('Run Top 10'):
    with st.spinner('Executing top 10 tests...'):
        resp = requests.post(f"{BACKEND}/execute", params={'target_url': target_url, 'top_k': 10})
        if resp.status_code == 200:
            data = resp.json()
            st.success('Execution finished')
            st.write(data.get('report_summary'))
            st.session_state['last_report'] = data.get('report_path')
        else:
            st.error(f"Execution error: {resp.text}")

if st.button('View Report'):
    path = st.session_state.get('last_report')
    if not path:
        st.warning('No report available — run execution first')
    else:
        # call backend report
        resp = requests.get(f"{BACKEND}/report")
        if resp.status_code == 200:
            try:
                report_json = json.loads(resp.text)
                st.json(report_json)
                # show artifacts list for results
                if 'results' in report_json:
                    for r in report_json['results']:
                        st.write(f"Test {r['id']} — status: {r['status']}")
                        for a in r.get('artifacts', []):
                            st.write('Artifact:', a)
            except Exception as e:
                st.text(resp.text)
        else:
            st.error('Could not fetch report')
st.markdown('---')
st.markdown('**Notes**: This POC will simulate runs if Playwright is not installed. To enable full browser automation install Playwright and run `playwright install`.')
