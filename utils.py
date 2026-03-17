import streamlit as st
import random
import country_converter as coco
from collections import Counter

## function to include and reshape logo. 
def add_logo():
    st.markdown(
        """
        <style>
            [data-testid="stSidebarNav"] {
                background-image: url(https://images.squarespace-cdn.com/content/v1/5dd3cc5b7fd99372fbb04561/11220443-3caa-4681-9e3c-b518097ea2d0/Official+logo_fullname_fullcolour_for+dark+bg+-+no+outline%40FFNPT.png?format=100w',use_column_width='auto', width=200,)
                background-repeat: no-repeat;
                padding-top: 120px;
                background-position: 20px 20px;
            }
            [data-testid="stSidebarNav"]::before {
                content: "My Company Name";
                margin-left: 20px;
                margin-top: 20px;
                font-size: 30px;
                position: relative;
                top: 100px;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

## convert data to excel
def convert_df(df):
    # IMPORTANT: Cache the conversion to prevent computation on every rerun
    return df.to_csv(index=False).encode("utf-8")

## Create a function to convert country names to ISO codes
def get_iso_code(country):
    try:
        return coco.convert(names=country, to="ISO3")
    except:
        return None

## lookup tables for progress markers - a) progress level and b) pathway
progress_level_dict = {
    #national governments
    "National government officials from targeted countries engage with Treaty Initiative (meet, attend TI events, share information, establish relationship).":"Expect to see",
    "National government officials from targeted countries make public commitments or statements on the non-proliferation of fossil fuels.":"Expect to see",
    "National governments from targeted countries make a formal commitment to work toward a non-proliferation fossil fuel treaty.":"Expect to see",
    "Convene or join a high-level meeting with representatives at the ministerial level to discuss the treaty (within or outside the UN).":"Expect to see",
    "National government staff lobby other governments to endorse the treaty.":"Like to see",
    "National government diplomats coordinate with other countries to promote the treaty within the UN system.":"Like to see",
    "National governments join existing complementary alliances aimed at fossil fuel non-proliferation.":"Like to see",
    "National governments announce intentions to end exploration for fossil fuels.":"Like to see",
    "National governments develop just transition plans in consultation plans with citizens, organisations, the energy sector and other key economic sectors.":"Like to see",
    "Endorsing countries come together as a core group to shepherd the negotiation process.":"Like to see",
    "National governments ensure the end of new exploration and expansion of fossil fuel reserves and ensure an equitable phase out of fossil fuels.":"Love to see",
    "National governments participate in the negotiations for a fossil fuel non-proliferation treaty.":"Love to see",
    "Wealthy countries provide financial support to developing countries transition away from fossil fuels.":"Love to see",
    #though leaders
    "Engage with the Treaty Team by responding to requests from the treaty team on key campaign moments.":"Expect to see",
    "Publish messages appropriate to their constituencies about the harmful effects of fossil fuel production and use, including sharing social media content.":"Expect to see",
    "Publicly call for a Fossil Fuel Treaty and become a Treaty Champion.":"Expect to see",
    "Media monitoring software shows increased or improved coverage for fossil fuel supply issues.":"Like to see",
    "Narrative trends/analysis shows Fossil Fuel Treaty narratives are influencing the broader context of supply side and climate change debate in a way that is helping shift the overall narrative on fossil fuels.":"Like to see",
    "Champions craft their own messages around Treaty tailored to their own audiences.":"Like to see",
    "Champions advocate for others (their peers and their own audiences) to call for a Fossil Fuel Treaty.":"Like to see",
    "Champions join campaigns of the Treaty Initiative and/or other organisations to push for Treaty messaging and goals.":"Like to see",
    "Comment publicly on national government or multilateral supply side policies, actions and/or events.":"Like to see",
    "Advocate for national governments to endorse the call for a treaty.":"Like to see",
    "Influential media outlets support Treaty messaging as their editorial position.":"Love to see",
    "Influential (elected) politicians advocate for their national governments to endorse.":"Love to see",
    #cso project partners
    "Endorse the treaty & make this endorsement public through social media.":"Expect to see",
    "Civil society organisations who have endorsed the treaty, share information about their endorsement of the Treaty Initiative through blogs, op eds, media coverage, press releases or other public statements.":"Expect to see",
    "Core partners present clear messages to their constituencies and targets of influence for a just transition away from fossil fuels. (count # OF MESSAGES or communication events -- blog, webinar, presentation) AND # OF PEOPLE REACHED (progress should be tracked qualitatively as well as quantitatively e.g., “clear messages to constituents” and “clear messages to targets of influence”).":"Expect to see",
    "Core partners advocate for their peers or constituents to endorse the call for a Treaty. (# of core partners who advocate peers to endorse the treaty).":"Expect to see",
    "Core project partners engaged in key moments/strategies in the Initiative (e.g. health letter, webinar, NY climate week are key moments) join Treaty Initiative Working Groups and actively participate in campaign coordination, strategy development and major projects. (count # of core partners attending monthly network meetings, working groups, etc.); (qualitative notes on “actively participate in ….” should also be tracked on the outcome template).":"Like to see",
    "Civil society organisations enter a formal partnership proposal for scaling work on the Treaty campaign. (this would be counted as # of core partners with funded projects; track by region and constituency - e.g. health, faith, labour, indigenous).":"Like to see",
    "Partners organise advocacy campaigns and events calling for a Fossil Fuel Treaty (Count this as # of advocacy events/tactics organised by the core partner).":"Like to see",
    "Core partners innovate new tactics (new activities, ideas) for elevating the voice of civil society and excluded groups to advocate for a just transition.": "Love to see",
    "Advocate for subnational and national governments to endorse the Treaty.": "Love to see",
    "Core partners reach groups/stakeholders beyond what was planned in their proposal such as labour, environmental, faith, peace and security, youth, Indigenous, and women’s groups and advocate for a just transition.": "Love to see",
    "Partners work with allies to engage and pressure subnational and national governments to implement policies and practices that they committed to as part of Treaty endorsement.": "Love to see",
    "Partners collaborate with the Treaty Initiative to joint fundraise for scaling up advocacy actions.": "Love to see",
    #cso general
    "Endorse the treaty (Count all # Endorsements).":"Expect to see",
    "Announce endorsement publicly via social media (Count # social media posts on Treaty from CSOs).":"Expect to see",
    "Civil society post blogs, op eds, press releases or other public statements publicly pushing for Treaty (# public statements).":"Like to see",
    "Civil society enter a formal partnership proposal for scaling work on the Treaty campaign (# grants).":"Like to see",
    "Civil society dedicated capacity to campaign for a Treaty, engage in key moments/strategies/working groups in the initiative (count # of attending network meetings, working groups).":"Like to see",
    "Civil society organisations organise public advocacy campaigns and events calling for a Fossil Fuel Treaty and participate in the campaigns of others for phasing out fossil fuels in a just and equitable manner. (# of advocacy events/tactics organised by general CSOs).":"Love to see",
    "Civil society organisations advocate for sub-national and national governments to endorse the Treaty (# direct advocacy attempts to governments).":"Love to see",
    "CSOs work with allies to engage and pressure subnational and national governments to implement policies and practices that they committed as part of Treaty endorsement.":"Love to see",
    #multi
    "Multilateral organisations regularly engage with the Treaty Initiative to discuss supply side issues.":"Expect to see",
    "Multilateral organisations make public pronouncements on the need to transition away from coal, oil and gas.":"Expect to see",
    "High level representatives of multilateral organisations, like UN Secretary General or WHO, endorse the call for a non-proliferation treaty.":"Expect to see",
    "Multilateral organisations convene events with experts and government officials to discuss supply side issues.":"Like to see",
    "Multilateral organisations include supply side issues in meeting agendas for regional or international events and negotiations.":"Like to see",
    "Multilateral organisations conduct and publish research on impacts of fossil fuels on climate change.":"Like to see",
    "Those high-level representatives of multilateral organisations who have endorsed the call for a treaty will encourage national governments to do the same.":"Like to see",
    "The appropriate multilateral agency convenes a meeting among government officials to discuss multilateral governance mechanisms to constrain and regulate the production of fossil fuels.":"Love to see",
    "Multilateral organisations support the creation of a negotiations process.":"Love to see",
    "Multilateral organisations create new mechanisms to constrain and regulate exploration and production of fossil fuels at multilateral level.":"Love to see",
    #sub-gov
    "Subnational government officials engage with the Treaty Initiative (consistent communication).":"Expect to see",
    "Make public pronouncements on the non-proliferation of fossil fuels and the benefits of alternative energy sources.":"Expect to see",
    "Endorse the call for a non-proliferation treaty, either through a formal endorsement resolution or signing the Treaty Mayor’s Declaration.":"Expect to see",
    "Advocate for other cities, subnational governments, or networks (e.g., C40, ICLEI, Under2 Coalition) to support a Fossil Fuel Treaty.":"Like to see",
    "Lobby national governments to endorse the treaty and reduce fossil fuel production.":"Like to see",
    "Implement measures or use templates provided by the TI (e.g., in the toolkit) in order to adopt concrete measures to manage a just transition and decrease fossil fuel production in their own jurisdiction.":"Love to see",



    }


pathway_level_dict = {
    #national governments
    "National government officials from targeted countries engage with Treaty Initiative (meet, attend TI events, share information, establish relationship).":"Develop Multilateral Governance Mechanisms",
    "National government officials from targeted countries make public commitments or statements on the non-proliferation of fossil fuels.":"Shift Social Norms",
    "National governments from targeted countries make a formal commitment to work toward a non-proliferation fossil fuel treaty.":"Develop Multilateral Governance Mechanisms",
    "Convene or join a high-level meeting with representatives at the ministerial level to discuss the treaty (within or outside the UN).":"Develop Multilateral Governance Mechanisms",
    "National government staff lobby other governments to endorse the treaty.":"Develop Multilateral Governance Mechanisms",
    "National government diplomats coordinate with other countries to promote the treaty within the UN system.":"Develop Multilateral Governance Mechanisms",
    "National governments join existing complementary alliances aimed at fossil fuel non-proliferation.":"Develop Multilateral Governance Mechanisms",
    "National governments announce intentions to end exploration for fossil fuels.":"Shift Social Norms",
    "National governments develop just transition plans in consultation plans with citizens, organisations, the energy sector and other key economic sectors.":"Develop Equity Centered Frameworks for Production Decline",
    "Endorsing countries come together as a core group to shepherd the negotiation process.":"Develop Multilateral Governance Mechanisms",
    "National governments ensure the end of new exploration and expansion of fossil fuel reserves and ensure an equitable phase out of fossil fuels.":"Develop Equity Centered Frameworks for Production Decline",
    "National governments participate in the negotiations for a fossil fuel non-proliferation treaty.":"Develop Multilateral Governance Mechanisms",
    "Wealthy countries provide financial support to developing countries transition away from fossil fuels.":"Develop Equity Centered Frameworks for Production Decline",
    #though leaders
    "Engage with the Treaty Team by responding to requests from the treaty team on key campaign moments.":"Shift Social Norms",
    "Publish messages appropriate to their constituencies about the harmful effects of fossil fuel production and use, including sharing social media content.":"Shift Social Norms",
    "Publicly call for a Fossil Fuel Treaty and become a Treaty Champion.":"Shift Social Norms",
    "Media monitoring software shows increased or improved coverage for fossil fuel supply issues.":"Shift Social Norms",
    "Narrative trends/analysis shows Fossil Fuel Treaty narratives are influencing the broader context of supply side and climate change debate in a way that is helping shift the overall narrative on fossil fuels.":"Shift Social Norms",
    "Champions craft their own messages around Treaty tailored to their own audiences.":"Shift Social Norms",
    "Champions advocate for others (their peers and their own audiences) to call for a Fossil Fuel Treaty.":"Shift Social Norms",
    "Champions join campaigns of the Treaty Initiative and/or other organisations to push for Treaty messaging and goals.":"Shift Social Norms",
    "Comment publicly on national government or multilateral supply side policies, actions and/or events.":"Shift Social Norms",
    "Advocate for national governments to endorse the call for a treaty.":"Develop Multilateral Governance Mechanisms",
    "Influential media outlets support Treaty messaging as their editorial position.":"Shift Social Norms",
    "Influential (elected) politicians advocate for their national governments to endorse.":"Shift Social Norms",
    #cso project partners
    "Endorse the treaty & make this endorsement public through social media.":"Shift Social Norms",
    "Civil society organisations who have endorsed the treaty, share information about their endorsement of the Treaty Initiative through blogs, op eds, media coverage, press releases or other public statements.":"Shift Social Norms",
    "Core partners present clear messages to their constituencies and targets of influence for a just transition away from fossil fuels. (count # OF MESSAGES or communication events -- blog, webinar, presentation) AND # OF PEOPLE REACHED (progress should be tracked qualitatively as well as quantitatively e.g., “clear messages to constituents” and “clear messages to targets of influence”).":"Shift Social Norms",
    "Core partners advocate for their peers or constituents to endorse the call for a Treaty. (# of core partners who advocate peers to endorse the treaty).":"Shift Social Norms",
    "Core project partners engaged in key moments/strategies in the Initiative (e.g. health letter, webinar, NY climate week are key moments) join Treaty Initiative Working Groups and actively participate in campaign coordination, strategy development and major projects. (count # of core partners attending monthly network meetings, working groups, etc.); (qualitative notes on “actively participate in ….” should also be tracked on the outcome template).":"Shift Social Norms",
    "Civil society organisations enter a formal partnership proposal for scaling work on the Treaty campaign. (this would be counted as # of core partners with funded projects; track by region and constituency - e.g. health, faith, labour, indigenous).":"Shift Social Norms",
    "Partners organise advocacy campaigns and events calling for a Fossil Fuel Treaty (Count this as # of advocacy events/tactics organised by the core partner).":"Shift Social Norms",
    "Core partners innovate new tactics (new activities, ideas) for elevating the voice of civil society and excluded groups to advocate for a just transition.": "Develop Equity Centred Frameworks for Production Decline",
    "Advocate for subnational and national governments to endorse the Treaty.": "Shift Social Norms",
    "Core partners reach groups/stakeholders beyond what was planned in their proposal such as labour, environmental, faith, peace and security, youth, Indigenous, and women’s groups and advocate for a just transition.": "Develop Equity Centred Frameworks for Production Decline",
    "Partners work with allies to engage and pressure subnational and national governments to implement policies and practices that they committed to as part of Treaty endorsement.": "Develop Multilateral Governance Mechanisms",
    "Partners collaborate with the Treaty Initiative to joint fundraise for scaling up advocacy actions.": "Develop Multilateral Governance Mechanisms",
    #cso general
    "Endorse the treaty (Count all # Endorsements).":"Shift Social Norms",
    "Announce endorsement publicly via social media (Count # social media posts on Treaty from CSOs).":"Shift Social Norms",
    "Civil society post blogs, op eds, press releases or other public statements publicly pushing for Treaty (# public statements).":"Shift Social Norms",
    "Civil society enter a formal partnership proposal for scaling work on the Treaty campaign (# grants).":"Shift Social Norms",
    "Civil society dedicated capacity to campaign for a Treaty, engage in key moments/strategies/working groups in the initiative (count # of attending network meetings, working groups).":"Like to see",
    "Civil society organisations organise public advocacy campaigns and events calling for a Fossil Fuel Treaty and participate in the campaigns of others for phasing out fossil fuels in a just and equitable manner. (# of advocacy events/tactics organised by general CSOs).":"Develop Equity Centred Frameworks for Production Decline",
    "Civil society organisations advocate for sub-national and national governments to endorse the Treaty (# direct advocacy attempts to governments).":"Develop Multilateral Governance Mechanisms",
    "CSOs work with allies to engage and pressure subnational and national governments to implement policies and practices that they committed as part of Treaty endorsement.":"Develop Equity Centred Frameworks for Production Decline",
    #multi
    "Multilateral organisations regularly engage with the Treaty Initiative to discuss supply side issues.":"Shift Social Norms",
    "Multilateral organisations make public pronouncements on the need to transition away from coal, oil and gas.":"Shift Social Norms",
    "High level representatives of multilateral organisations, like UN Secretary General or WHO, endorse the call for a non-proliferation treaty.":"Shift Social Norms",
    "Multilateral organisations convene events with experts and government officials to discuss supply side issues.":"Develop Multilateral Governance Mechanisms",
    "Multilateral organisations include supply side issues in meeting agendas for regional or international events and negotiations.":"Develop Multilateral Governance Mechanisms",
    "Multilateral organisations conduct and publish research on impacts of fossil fuels on climate change.":"Shift Social Norms",
    "Those high-level representatives of multilateral organisations who have endorsed the call for a treaty will encourage national governments to do the same.":"Develop Multilateral Governance Mechanisms",
    "The appropriate multilateral agency convenes a meeting among government officials to discuss multilateral governance mechanisms to constrain and regulate the production of fossil fuels.":"Develop Multilateral Governance Mechanisms",
    "Multilateral organisations support the creation of a negotiations process.":"Develop Multilateral Governance Mechanisms",
    "Multilateral organisations create new mechanisms to constrain and regulate exploration and production of fossil fuels at multilateral level.":"Develop Multilateral Governance Mechanisms",
    #sub-gov
    "Subnational government officials engage with the Treaty Initiative (consistent communication).":"Shift Social Norms",
    "Make public pronouncements on the non-proliferation of fossil fuels and the benefits of alternative energy sources.":"Shift Social Norms",
    "Endorse the call for a non-proliferation treaty, either through a formal endorsement resolution or signing the Treaty Mayor’s Declaration.":"Shift Social Norms",
    "Advocate for other cities, subnational governments, or networks (e.g., C40, ICLEI, Under2 Coalition) to support a Fossil Fuel Treaty.":"Shift Social Norms",
    "Lobby national governments to endorse the treaty and reduce fossil fuel production.":"Develop Multilateral Governance Mechanisms",
    "Implement measures or use templates provided by the TI (e.g., in the toolkit) in order to adopt concrete measures to manage a just transition and decrease fossil fuel production in their own jurisdiction.":"Develop Equity Centred Frameworks for Production Decline",
    }

