import streamlit as st
from datetime import date

st.set_page_config(page_title="Jobify | Career Workspace", page_icon="💼", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
[data-testid="stAppViewContainer"]{background:#f5f7fa}
.block-container{max-width:1260px;padding-top:1.8rem}
section[data-testid="stSidebar"]{background:#111827}
section[data-testid="stSidebar"] *{color:#e5e7eb}
.brand{font:800 1.6rem Manrope;color:white;padding:.4rem 0}
.brand span{color:#94a3ff}
.sidebar-sub{color:#9ca3af;font-size:.72rem;letter-spacing:1.4px;margin-bottom:1.8rem}
.eyebrow{font-size:.7rem;letter-spacing:1.4px;font-weight:700;color:#64748b}
.page-title{font:800 2rem Manrope;color:#172033;letter-spacing:-.8px;margin:.25rem 0}
.subtitle{color:#667085;margin-bottom:1.4rem}
.hero{background:linear-gradient(115deg,#172554,#303f83);padding:28px 30px;border-radius:16px;color:white;margin-bottom:20px}
.hero h2{font:800 1.6rem Manrope;color:white;margin:8px 0}
.hero p{color:#dbe4ff;margin:0}
.tag{background:#34457f;color:#e0e7ff;padding:5px 10px;border-radius:20px;font-size:.72rem}
.metric{background:white;border:1px solid #e6eaf0;border-radius:13px;padding:17px;min-height:108px}
.metric-label{font-size:.78rem;color:#667085;font-weight:600}
.metric-value{font:800 1.9rem Manrope;color:#172033;margin-top:5px}
.metric-note{font-size:.72rem;color:#98a2b3}
.jobbox{background:white;border:1px solid #e6eaf0;border-radius:12px;padding:15px 17px;margin:8px 0}
.jobname{font-weight:700;color:#172033}
.jobmeta{font-size:.82rem;color:#667085;margin-top:4px}
.pill{background:#eef2ff;color:#434db5;border-radius:20px;padding:4px 9px;font-size:.7rem;font-weight:700}
.stButton>button{border-radius:8px;font-weight:600}
</style>
""", unsafe_allow_html=True)

if "jobs" not in st.session_state:
    st.session_state.jobs = [
        {"id":1,"title":"Python Developer","company":"Northstar Technologies","location":"Bengaluru, India","type":"Full-time","status":"Applied","salary":"₹6–9 LPA","date":"2026-12-12"},
        {"id":2,"title":"Backend Engineer","company":"Aster Digital","location":"Remote, India","type":"Remote","status":"Interview","salary":"₹8–12 LPA","date":"2026-12-10"},
        {"id":3,"title":"Django Developer Intern","company":"Bluepeak Labs","location":"Hyderabad, India","type":"Internship","status":"Interested","salary":"₹20k/month","date":"2026-12-08"},
        {"id":4,"title":"Software Engineer","company":"Vertex Systems","location":"Pune, India","type":"Full-time","status":"Offer","salary":"₹10–14 LPA","date":"2026-12-05"},
    ]
if "saved" not in st.session_state: st.session_state.saved={1,3}
if "next_id" not in st.session_state: st.session_state.next_id=5

with st.sidebar:
    st.markdown('<div class="brand">job<span>ify</span></div><div class="sidebar-sub">CAREER WORKSPACE</div>',unsafe_allow_html=True)
    page=st.radio("WORKSPACE",["Dashboard","Find opportunities","My applications","Saved jobs","Add opportunity"])
    st.divider()
    st.caption("PERSONAL WORKSPACE")
    st.markdown("**Candidate account**")
    st.caption("Demo profile")
    st.divider()
    st.caption("Jobify · Streamlit edition")

jobs=st.session_state.jobs
def heading(t,s):
    st.markdown(f'<div class="eyebrow">JOBIFY WORKSPACE</div><div class="page-title">{t}</div><div class="subtitle">{s}</div>',unsafe_allow_html=True)
def card(j,save=True):
    a,b=st.columns([4,1])
    with a:
        st.markdown(f'<div class="jobname">{j["title"]}</div><div class="jobmeta">{j["company"]} · {j["location"]}</div>',unsafe_allow_html=True)
        st.caption(f'{j["type"]} · {j["salary"]} · Added {j["date"]}')
    with b:
        st.markdown(f'<span class="pill">{j["status"]}</span>',unsafe_allow_html=True)
        if save:
            label="Saved ★" if j["id"] in st.session_state.saved else "☆ Save"
            if st.button(label,key=f'save{j["id"]}'):
                if j["id"] in st.session_state.saved: st.session_state.saved.remove(j["id"])
                else: st.session_state.saved.add(j["id"])
                st.rerun()
    st.divider()

if page=="Dashboard":
    heading("Dashboard","A clear view of your job search activity and next steps.")
    st.markdown('<div class="hero"><span class="tag">YOUR CAREER, IN ONE PLACE</span><h2>Build momentum in your job search.</h2><p>Track opportunities, stay on top of interviews and keep every application organised.</p></div>',unsafe_allow_html=True)
    metrics=[("Tracked opportunities",len(jobs),"Across all sources"),("Applications sent",sum(j["status"] in ["Applied","Interview","Offer","Rejected"] for j in jobs),"Roles in your pipeline"),("Interviews",sum(j["status"]=="Interview" for j in jobs),"Keep preparing"),("Offers",sum(j["status"]=="Offer" for j in jobs),"Great progress")]
    cols=st.columns(4)
    for c,(name,val,note) in zip(cols,metrics):
        with c: st.markdown(f'<div class="metric"><div class="metric-label">{name}</div><div class="metric-value">{val}</div><div class="metric-note">{note}</div></div>',unsafe_allow_html=True)
    st.write("")
    left,right=st.columns([1.6,1])
    with left:
        st.subheader("Recent opportunities")
        for j in jobs[::-1]: 
            with st.container(border=True): card(j)
    with right:
        st.subheader("Application pipeline")
        for status in ["Interested","Applied","Interview","Offer","Rejected"]:
            n=sum(j["status"]==status for j in jobs)
            st.write(f"**{status}**")
            st.progress(n/max(1,len(jobs)),text=f"{n} role(s)")
        st.info("Keep application statuses up to date as you hear back.")

elif page=="Find opportunities":
    heading("Find opportunities","Search and organise roles that align with your experience.")
    q=st.text_input("Search by role, company or location",placeholder="e.g. Python Developer")
    c1,c2=st.columns(2)
    typ=c1.selectbox("Employment type",["All types","Full-time","Remote","Internship","Part-time","Contract"])
    status=c2.selectbox("Application status",["All statuses","Interested","Applied","Interview","Offer","Rejected"])
    found=[j for j in jobs if q.lower() in (j["title"]+j["company"]+j["location"]).lower() and (typ=="All types" or typ==j["type"]) and (status=="All statuses" or status==j["status"])]
    st.caption(f"{len(found)} opportunities")
    for j in found:
        with st.container(border=True): card(j)

elif page=="My applications":
    heading("My applications","Manage your application pipeline and track each outcome.")
    for j in jobs:
        with st.container(border=True):
            a,b,c=st.columns([3,1.5,1])
            a.markdown(f'**{j["title"]}**  \n{j["company"]} · {j["location"]}')
            opts=["Interested","Applied","Interview","Offer","Rejected"]
            new=b.selectbox("Status",opts,index=opts.index(j["status"]),key=f'status{j["id"]}')
            c.caption(j["salary"])
            if new!=j["status"]: j["status"]=new; st.rerun()

elif page=="Saved jobs":
    heading("Saved jobs","A shortlist of roles you want to revisit.")
    saved=[j for j in jobs if j["id"] in st.session_state.saved]
    if not saved: st.info("No saved roles yet. Browse opportunities and save roles.")
    for j in saved:
        with st.container(border=True): card(j)

elif page=="Add opportunity":
    heading("Add an opportunity","Keep every role and its details organised.")
    with st.container(border=True):
        with st.form("add",clear_on_submit=True):
            a,b=st.columns(2)
            title=a.text_input("Job title *")
            company=b.text_input("Company *")
            location=a.text_input("Location")
            typ=b.selectbox("Employment type",["Full-time","Remote","Internship","Part-time","Contract"])
            salary=a.text_input("Salary / stipend")
            source=b.text_input("Source")
            submitted=st.form_submit_button("Add opportunity",type="primary",use_container_width=True)
            if submitted:
                if not title.strip() or not company.strip(): st.error("Job title and company are required.")
                else:
                    jobs.append({"id":st.session_state.next_id,"title":title.strip(),"company":company.strip(),"location":location or "Not specified","type":typ,"status":"Interested","salary":salary or "Not specified","date":date.today().isoformat()})
                    st.session_state.next_id+=1
                    st.success("Opportunity added.")
                    st.rerun()
