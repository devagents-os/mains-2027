CONT = {
 "WEB-sanfoundry-scitech-mcq": dict(
   title="Sanfoundry MCQ pages (Nanotechnology 1000-MCQ index + Nanotribology set; Robotics Set 7; AI Intelligent Agents & Environment 1; DBMS Normal Forms; Network Security SSL I; Difference between Active and Passive Attack; Dijkstra MCQ; Computer Fundamentals Complements)",
   url="https://www.sanfoundry.com/1000-nanotechnology-questions-answers/", pages=40, est=True, access="free web (blocks curl/fetch_content; firecrawl_scrape works)"),
 "WEB-testbook-scitech-mcq": dict(
   title="Testbook objective-question pages: Global Positioning Systems MCQ; NavIC Q&A (pre-exam uploads)",
   url="https://testbook.com/objective-questions/mcq-on-global-positioning-systems--6458a445cc3dab39ce1a1c11", pages=6, est=True, access="free web (firecrawl_scrape)"),
}
ADD = {}
S="WEB-sanfoundry-scitech-mcq"; T="WEB-testbook-scitech-mcq"
ADD["P2-Q001"] = [dict(unit=S, g="C2", loc="https://www.sanfoundry.com/network-security-questions-answers-socket-secure-layer-i/ · Q3 explanation", snip="Passive attacks include eavesdropping on network traffic between browser and server"),
  dict(unit=S, g="C2", loc="https://www.sanfoundry.com/difference-between-active-attack-and-passive-attack/ · comparison table", snip="Replay attacks, Message Modification, Denial of Service (DoS), and Masquerade")]
ADD["P2-Q009"] = [dict(unit=S, g="C1", loc="https://www.sanfoundry.com/nanotechnology-questions-answers-nanotribology/ · Q2", snip="Why are problems of friction and wear more critical in case of nanodevices? a) High surface to volume ratio")]
ADD["P2-Q017"] = [dict(unit=T, g="C1", loc="https://testbook.com/objective-questions/mcq-on-global-positioning-systems--6458a445cc3dab39ce1a1c11 · Question 2", snip="Which of the following is not a segment of Global Positioning System ? ... Option 2 : Independent segment")]
ADD["P2-Q018"] = [dict(unit=S, g="C3", loc="https://www.sanfoundry.com/computer-fundamentals-questions-answers-complements/ · Q2", snip="2's complement is obtained by adding 1 to 1's complement of a number.")]
ADD["P2-Q023"] = [dict(unit=S, g="C1", loc="https://www.sanfoundry.com/1000-nanotechnology-questions-answers/ · index page sample question", snip="Which technique is commonly used for the fabrication of nanoparticles? ... d) Lithography")]
ADD["P2-Q026"] = [dict(unit=S, g="C2", loc="https://www.sanfoundry.com/robotics-mcq-set-7/ · Q5", snip="Manipulator Jacobian gives the relation between Cartesian velocities of end effector to linear velocities.")]
ADD["P2-Q035"] = [dict(unit=S, g="C3", loc="https://www.sanfoundry.com/dijkstras-algorithm-multiple-choice-questions-answers-mcqs/ · Q1 explanation", snip="Dijkstra's Algorithm is used for solving single source shortest path problems.")]
ADD["P2-Q041"] = [dict(unit=S, g="C2", loc="https://www.sanfoundry.com/database-mcqs-normal-forms/ · explanation of normalisation question", snip="Normalisation is the process of removing redundancy and unwanted data.")]
ADD["P2-Q043"] = [dict(unit=S, g="C2", loc="https://www.sanfoundry.com/artificial-intelligence-mcqs-intelligent-agents-environment-1/ · Q8 explanation", snip="a rational agent should select an action that is expected to maximize its performance measure")]
ADD["P2-Q044"] = [dict(unit=T, g="C2", loc="https://testbook.com/question-answer/the-independent-indian-satellites-based-positioni--695418bfe94a254009fdae6d · solution", snip="NAVIC is an independent Indian Satellite based positioning system.")]
