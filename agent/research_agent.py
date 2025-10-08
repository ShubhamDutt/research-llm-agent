"""Main research agent implementation using LangChain."""

from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.schema import SystemMessage, HumanMessage
from typing import Dict, List, Optional
import os

from .tools_setup import setup_composio_tools
from .prompts import (
    RESEARCH_AGENT_SYSTEM_PROMPT,
    QUESTION_GENERATION_PROMPT,
    REPORT_COMPILATION_PROMPT
)


class ResearchAgent:
    """Advanced AI Research Agent using LangChain and Composio."""
    
    def __init__(self, model_provider: str = "openai", model_name: Optional[str] = None):
        """
        Initialize the research agent.
        
        Args:
            model_provider: "openai" or "ollama"
            model_name: Specific model name (optional)
        """
        self.model_provider = model_provider
        self.model_name = model_name or self._get_default_model()
        self.llm = self._initialize_llm()
        self.tools = setup_composio_tools()
        self.agent_executor = self._create_agent()
        
    def _get_default_model(self) -> str:
        """Get default model based on provider."""
        if self.model_provider == "openai":
            return os.getenv("MODEL_NAME", "gpt-4-turbo-preview")
        else:  # ollama
            return os.getenv("MODEL_NAME", "llama2")
    
    def _initialize_llm(self):
        """Initialize the language model."""
        if self.model_provider == "openai":
            return ChatOpenAI(
                model=self.model_name,
                temperature=0.7,
                openai_api_key=os.getenv("OPENAI_API_KEY")
            )
        else:  # ollama
            base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
            return ChatOllama(
                model=self.model_name,
                base_url=base_url,
                temperature=0.7
            )
    
    def _create_agent(self) -> AgentExecutor:
        """Create the LangChain agent with tools."""
        # Create prompt template
        prompt = ChatPromptTemplate.from_messages([
            ("system", RESEARCH_AGENT_SYSTEM_PROMPT),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        # Create agent
        agent = create_openai_functions_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
        
        # Create agent executor
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            max_iterations=10,
            handle_parsing_errors=True
        )
        
        return agent_executor
    
    def generate_research_questions(self, topic: str) -> List[str]:
        """
        Generate research questions for the given topic.
        
        Args:
            topic: Research topic
            
        Returns:
            List of research questions
        """
        prompt = QUESTION_GENERATION_PROMPT.format(topic=topic)
        response = self.llm.invoke([HumanMessage(content=prompt)])
        
        # Parse questions from response
        questions = []
        for line in response.content.split('\n'):
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith('-')):
                # Remove numbering and clean up
                question = line.lstrip('0123456789.-) ').strip()
                if question:
                    questions.append(question)
        
        return questions
    
    def research_question(self, question: str) -> str:
        """
        Research a specific question using available tools.
        
        Args:
            question: Research question
            
        Returns:
            Research findings
        """
        research_prompt = f"""Research the following question thoroughly:

Question: {question}

Use available search tools to find relevant, accurate information. Provide a comprehensive answer with key insights."""
        
        result = self.agent_executor.invoke({"input": research_prompt})
        return result["output"]
    
    def conduct_full_research(self, topic: str, num_questions: int = 3) -> Dict:
        """
        Conduct comprehensive research on a topic.
        
        Args:
            topic: Research topic
            num_questions: Number of research questions to generate
            
        Returns:
            Dictionary with questions, findings, and compiled report
        """
        # Generate research questions
        all_questions = self.generate_research_questions(topic)
        questions = all_questions[:num_questions]
        
        # Research each question
        findings = {}
        for i, question in enumerate(questions, 1):
            findings[question] = self.research_question(question)
        
        # Compile report
        findings_text = "\n\n".join([
            f"Q{i}: {q}\nA: {a}" 
            for i, (q, a) in enumerate(findings.items(), 1)
        ])
        
        report_prompt = REPORT_COMPILATION_PROMPT.format(
            topic=topic,
            findings=findings_text
        )
        
        report = self.llm.invoke([HumanMessage(content=report_prompt)])
        
        return {
            "topic": topic,
            "questions": questions,
            "findings": findings,
            "report": report.content
        }
    
    def export_to_google_docs(self, report: str, title: str) -> str:
        """
        Export report to Google Docs.
        
        Args:
            report: Report content
            title: Document title
            
        Returns:
            Document URL or ID
        """
        export_prompt = f"""Create a Google Docs document with the following:

Title: {title}

Content:
{report}

Use the Google Docs tools to create and format this document professionally."""
        
        result = self.agent_executor.invoke({"input": export_prompt})
        return result["output"]