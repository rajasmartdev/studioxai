from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, KeepTogether
from reportlab.lib.units import mm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.utils import ImageReader
import os
BASE=os.path.dirname(__file__)
OUT=os.path.join(BASE,'House_Land_Page_Developer_Handoff.pdf')
NAVY=HexColor('#142c36'); GOLD=HexColor('#c6a36b'); PALE=HexColor('#f7f5f0'); INK=HexColor('#21343b'); MUTED=HexColor('#64747a'); LINE=HexColor('#e3e0d7'); WHITE=colors.white; SAGE=HexColor('#e9efeb')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='Cover',parent=styles['Title'],fontName='Helvetica-Bold',fontSize=27,leading=31,textColor=NAVY,spaceAfter=8))
styles.add(ParagraphStyle(name='Sub',parent=styles['Normal'],fontName='Helvetica',fontSize=10,leading=15,textColor=MUTED,spaceAfter=8))
styles.add(ParagraphStyle(name='H1x',parent=styles['Heading1'],fontName='Helvetica-Bold',fontSize=18,leading=22,textColor=NAVY,spaceAfter=8))
styles.add(ParagraphStyle(name='H2x',parent=styles['Heading2'],fontName='Helvetica-Bold',fontSize=11,leading=14,textColor=NAVY,spaceBefore=5,spaceAfter=5))
styles.add(ParagraphStyle(name='Bodyx',parent=styles['BodyText'],fontName='Helvetica',fontSize=8.5,leading=12,textColor=INK,spaceAfter=4))
styles.add(ParagraphStyle(name='Smallx',parent=styles['BodyText'],fontName='Helvetica',fontSize=7.2,leading=9.5,textColor=INK))
styles.add(ParagraphStyle(name='Tinyx',parent=styles['BodyText'],fontName='Helvetica',fontSize=6.5,leading=8.5,textColor=MUTED))
styles.add(ParagraphStyle(name='Eyebrowx',parent=styles['Normal'],fontName='Helvetica-Bold',fontSize=7,leading=9,textColor=GOLD,spaceAfter=6))
styles.add(ParagraphStyle(name='WhiteHead',parent=styles['Normal'],fontName='Helvetica-Bold',fontSize=7.5,leading=9,textColor=WHITE))
styles.add(ParagraphStyle(name='CellHead',parent=styles['Normal'],fontName='Helvetica-Bold',fontSize=7.5,leading=9,textColor=NAVY))

def P(t,s='Bodyx'): return Paragraph(t,styles[s])
def frame(c,doc):
 c.saveState(); w,h=A4
 c.setFillColor(NAVY); c.rect(0,h-8*mm,w,8*mm,fill=1,stroke=0)
 c.setFillColor(WHITE); c.setFont('Helvetica-Bold',7); c.drawString(14*mm,h-5.5*mm,'VALLEY HOMES GROUP')
 c.setFont('Helvetica',6.5); c.drawRightString(w-14*mm,h-5.5*mm,'HOUSE & LAND  /  DEVELOPER HANDOFF')
 c.setStrokeColor(LINE); c.line(14*mm,11*mm,w-14*mm,11*mm)
 c.setFillColor(MUTED); c.setFont('Helvetica',6); c.drawString(14*mm,7*mm,'Final page content, UX and implementation specification')
 c.drawRightString(w-14*mm,7*mm,str(doc.page).zfill(2)); c.restoreState()

def table(rows,widths,header=True):
 data=[]
 for i,row in enumerate(rows): data.append([P(x,'WhiteHead' if header and i==0 else 'Smallx') for x in row])
 t=Table(data,colWidths=widths,repeatRows=1 if header else 0)
 cmds=[('BOX',(0,0),(-1,-1),.5,LINE),('INNERGRID',(0,0),(-1,-1),.35,LINE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]
 if header: cmds += [('BACKGROUND',(0,0),(-1,0),NAVY),('BACKGROUND',(0,1),(0,-1),PALE)]
 t.setStyle(TableStyle(cmds)); return t
story=[]
# Cover
story += [Spacer(1,3*mm),P('DEVELOPER HANDOFF  /  PAGE 03','Eyebrowx'),P('House &amp; Land','Cover'),P('A complete buyer-focused landing page for Valley Homes Group, designed to turn three different starting points—owning land, searching for land, or researching a package—into relevant enquiries.','Sub')]
hero=Image(os.path.join(BASE,'assets','house-land-hero.jpg'),width=178*mm,height=70*mm)
story += [hero,Spacer(1,4*mm),P('<b>Visual direction</b>','H2x'),P('Continue the approved website system: deep navy <b>#142C36</b>, secondary navy <b>#1D3B45</b>, warm gold <b>#C6A36B</b>, light gold <b>#E5CFAA</b>, cream <b>#F7F5F0</b>, clean white surfaces and restrained borders. Use the same Georgia-style editorial headings and Inter/system sans-serif UI typography as the Home Designs page.','Bodyx')]
rows=[['PAGE AREA','DESIGN / CONTENT PURPOSE'],['Hero','“Find the right place. Build the right home.” with architectural image, two CTAs and three reassurance points.'],['Value strip','Four concise benefits: connected plan, design choice, site-aware advice and inclusions clarity.'],['Buyer pathways','Three cards: I already have land / I need help finding land / I want to understand the full package. Each CTA scrolls to the enquiry form and preselects the matching land status.'],['Home design suggestions','Feature Hampton and Meridian as starting points plus a link to the full design catalogue. Clearly mark imagery as illustrative.'],['Process and cost clarity','Four-step journey plus four cost components. Explain site-specific costs without inventing package totals.'],['FAQs and enquiry','Six useful FAQs and a page-specific form that captures land status, preferred suburb and optional budget.'],]
story += [Spacer(1,2*mm),table(rows,[42*mm,136*mm]),PageBreak()]
# UX and copy
story += [P('01  /  FINAL PAGE COPY','Eyebrowx'),P('The buyer journey is the page structure.','H1x'),P('The page is deliberately organised around the visitor’s actual situation rather than a generic list of house-and-land benefits.','Sub')]
rows=[['BUYER TYPE','MESSAGE AND NEXT ACTION'],['Land secured','“I already have land.” Invite the buyer to share block details and understand which home designs may be suitable for assessment.'],['Land search','“I need help finding land.” Ask for preferred suburbs and budget; avoid promising land sourcing or current stock unless Valley Homes confirms that service.'],['Package research','“I want to understand the full package.” Explain land, build, site-specific requirements and other costs; offer a consultation before commitment.']]
story += [table(rows,[38*mm,140*mm]),Spacer(1,5*mm),P('Hero copy','H2x'),P('<b>Find the right place. Build the right home.</b><br/>Bring your land search and home plans together. We’ll help you explore suitable home designs, understand the key costs and work out the next step towards building in Melbourne’s west.','Bodyx'),P('Primary CTA: <b>Start your house &amp; land enquiry</b> &nbsp;&nbsp; Secondary CTA: <b>Explore home designs</b>','Bodyx'),P('Process copy','H2x'),table([['STEP','CUSTOMER-FACING HEADING','SUPPORTING COPY'],['01','Tell us what you need','Share your preferred location, budget range, land status and the kind of home you have in mind.'],['02','Review land and design','Discuss the block details and explore home designs that may be suitable for further assessment.'],['03','Understand the costs','Identify the information needed to assess site costs, inclusions, options and overall project scope.'],['04','Agree the next step','Once the details are understood, the team can guide you through the appropriate next stage.']],[14*mm,42*mm,122*mm]),PageBreak()]
# Interaction and form
story += [P('02  /  UX, INTERACTIONS &amp; CONVERSION','Eyebrowx'),P('Make the enquiry relevant to the visitor.','H1x'),P('The page should reduce uncertainty before asking for contact details. Each pathway must lead into the same form, but with the visitor’s selected situation carried through.','Sub')]
rows=[['COMPONENT','REQUIRED BEHAVIOUR'],['Buyer-path cards','Each card scrolls to #enquiry and preselects the matching land-status option. Do not open a generic form with no context.'],['Home-design cards','Hampton and Meridian link to their model detail pages; catalogue CTA links to designs.html. Use approved production slugs.'],['FAQs','Native expandable rows; keyboard accessible, one question per row, concise answer copy.'],['Form','Required: full name, phone, email, land status. Optional: preferred suburb, budget range and message. Include client-approved privacy/consent wording.'],['Mobile action bar','Fixed bottom bar with Call and Enquire actions; respect safe-area inset and never obscure form controls.'],['Analytics','Track hero CTA, buyer-path selection, phone click, form start and successful form completion.']]
story += [table(rows,[42*mm,136*mm]),Spacer(1,5*mm),P('Form fields','H2x'),table([['FIELD','REQUIREMENT'],['Full name','Required; autocomplete name.'],['Phone number','Required; telephone input; autocomplete tel.'],['Email address','Required; email validation; autocomplete email.'],['Preferred suburb or area','Optional text field.'],['Land-search status','Required select: own land / land contract signed / looking for land / researching options.'],['Budget range','Optional select; ranges are enquiry qualifiers, not advertised package prices.'],['Additional details','Optional textarea.']],[47*mm,131*mm]),Spacer(1,5*mm),P('<b>Conversion principle:</b> Do not force a buyer to know their exact block or package details before making contact. The form should capture enough context for a useful first conversation, not behave like a contract application.','Bodyx'),PageBreak()]
# launch checks
story += [P('03  /  CONTENT SAFETY &amp; PRODUCTION','Eyebrowx'),P('No invented land packages. No false availability.','H1x'),P('The public site describes house-and-land packages as a service, but the reviewed live content did not expose a verified, current package inventory with estate, lot, land price, availability and total package price. The page therefore uses a guided enquiry model instead of fabricated package cards.','Sub')]
rows=[['DO NOT PUBLISH WITHOUT CONFIRMATION','WHY / REQUIRED ACTION'],['Estate names, lot numbers, lot dimensions or availability','Only add when current written land-provider information is available and regularly maintained.'],['House-and-land total package prices','Do not combine a home starting price with an assumed land price. Publish only a complete, current, clearly qualified package price.'],['“We find/source land for you” promise','Confirm whether Valley Homes actually provides land-sourcing assistance; if not, retain “discuss your land search” and adjust service expectations.'],['Site costs / fixed-cost claims','Explain precisely what is fixed, variable, included or excluded in the written quote.'],['Land partner logos or estate partnerships','Use only current approved partner relationships and approved brand assets.']]
story += [table(rows,[72*mm,106*mm]),Spacer(1,5*mm),P('Production checklist','H2x'),P('1. Replace generated architectural concepts with approved Valley Homes photography.<br/>2. Confirm service coverage and whether land-sourcing assistance is offered.<br/>3. Connect form to the approved CRM, spam protection, privacy policy and thank-you state.<br/>4. Confirm every menu and page slug against the production CMS.<br/>5. Test all links, keyboard navigation, mobile menu, form validation and sticky mobile CTA.<br/>6. Add analytics events for key conversion actions.<br/>7. Add verified packages only when live inventory and full price details are available.','Bodyx'),P('SEO setup','H2x'),P('<b>Title:</b> House &amp; Land Packages Melbourne West | Valley Homes Group<br/><b>Description:</b> Explore house and land options across Melbourne’s west with Valley Homes Group. Match a home design to your land goals and speak with our team about availability, inclusions and site-specific costs.<br/><b>Canonical:</b> https://www.thevalleyhomesgroup.com.au/house-land','Bodyx'),Spacer(1,4*mm),P('<b>Developer instruction:</b> Build the supplied HTML/CSS/JS as the page design and content baseline. Connect the production integrations and replace the illustrative images before launch. Do not invent package inventory or pricing to fill the page.','Bodyx')]
doc=SimpleDocTemplate(OUT,pagesize=A4,rightMargin=16*mm,leftMargin=16*mm,topMargin=15*mm,bottomMargin=16*mm,title='Valley Homes House & Land Developer Handoff',author='Valley Homes Group')
doc.build(story,onFirstPage=frame,onLaterPages=frame)
print(OUT)
