from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()


def main():
    information = '''
        Mahendra Singh Dhoni ([məˈɦeːnd̪ɾə ˈsɪŋɡʱ ˈd̪ʱoːniː] ⓘ; born 7 July 1981) is an Indian former cricketer who played as a right-handed batter and a wicket-keeper. Widely regarded as one of the most prolific wicket-keeper batsmen and captains, he represented the Indian cricket team and was the captain of the team in limited overs formats from 2007 to 2017 and in Test cricket from 2008 to 2014. Dhoni has captained the most number of international matches and is the most successful Indian captain. He has led India to victory in the 2007 ICC World Twenty20, the 2011 Cricket World Cup, and the 2013 ICC Champions Trophy, being the only captain to win three different limited overs ICC tournaments. He also led the teams that won the Asia Cup in 2010 and 2016, and was a member of the title-winning squad in 2018.

Born in Ranchi, Dhoni made his first-class debut for Bihar in 1999. He made his debut for the Indian cricket team on 23 December 2004 in an ODI against Bangladesh and played his first Test a year later against Sri Lanka. In 2007, he became the captain of the ODI team before taking over as captain in all formats by 2008. Dhoni retired from Test cricket in 2014 but continued playing in limited overs cricket until 2019. He has scored 17,266 runs in international cricket, including 10,773 runs at an average of more than 50 in ODIs.
    '''

    summary_prompt = """
        Given the information {information} about a person I want you to create:  

        1. A short summary
        2. Two intresting fact about them
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_prompt
    )

    llm = ChatOpenAI(temperature=0, model="gpt-5.6-sol")

    chain = summary_prompt_template | llm

    response = chain.invoke(input={"information": information})

    print(response.content)




if __name__ == "__main__":
    main()
