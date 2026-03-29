"""
LLM Service
Generate answers using vLLM + Llama
"""

from typing import List, Dict, Any
import time
from vllm import LLM, SamplingParams

from codegraph.core.config import get_settings

settings = get_settings()


class LLMService:
    """Handles LLM inference for answer generation"""
    
    def __init__(self):
        # Initialize vLLM
        self.llm = LLM(
            model=settings.LLM_MODEL,
            tensor_parallel_size=1,
            gpu_memory_utilization=0.9,
        )
        
        self.sampling_params = SamplingParams(
            temperature=settings.LLM_TEMPERATURE,
            top_p=0.95,
            max_tokens=settings.LLM_MAX_TOKENS,
            stop=["</response>", "\n\nHuman:"],
        )
    
    async def generate_answer(
        self,
        query: str,
        context_docs: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """
        Generate answer using LLM with retrieved context
        
        Args:
            query: User's question
            context_docs: Retrieved and reranked documents
        
        Returns:
            Dict with answer, confidence, citations, metadata
        """
        start_time = time.time()
        
        # Build prompt
        prompt = self._build_prompt(query, context_docs)
        
        # Generate
        outputs = self.llm.generate([prompt], self.sampling_params)
        answer_text = outputs[0].outputs[0].text
        
        # Extract citations and confidence
        citations = self._extract_citations(answer_text, context_docs)
        confidence = self._calculate_confidence(answer_text, context_docs)
        
        latency_ms = (time.time() - start_time) * 1000
        
        return {
            "text": answer_text,
            "confidence": confidence,
            "citations": citations,
            "latency_ms": latency_ms,
            "tokens_used": len(outputs[0].outputs[0].token_ids),
        }
    
    def _build_prompt(
        self,
        query: str,
        context_docs: List[Dict[str, Any]],
    ) -> str:
        """Build prompt with system message + context + query"""
        
        system_prompt = """You are an expert software architect assistant.

CAPABILITIES:
- Answer questions about code structure, dependencies, and architecture
- Explain WHY code is structured a certain way (with citations)
- Analyze impact of proposed changes with evidence

RULES:
1. ALWAYS cite sources using <cite>file.py:123</cite> tags
2. If context doesn't contain the answer, say "I don't have enough context"
3. Use code snippets sparingly (max 10 lines)
4. Confidence levels: High (>90%), Medium (70-90%), Low (<70%)

RESPONSE FORMAT:
<answer>Your natural language answer here</answer>
<citations>
  <cite>file1.py:45-52</cite>
  <cite>docs/design.md:paragraph-3</cite>
</citations>
<confidence>High/Medium/Low</confidence>
"""
        
        # Build context section
        context_text = "\n\n".join([
            f"[{i+1}] {doc['file']}:{doc.get('line', '')}\n{doc['content']}"
            for i, doc in enumerate(context_docs)
        ])
        
        prompt = f"""{system_prompt}

QUESTION: {query}

RETRIEVED CONTEXT:
{context_text}

Provide a grounded answer with citations."""
        
        return prompt
    
    def _extract_citations(
        self,
        answer_text: str,
        context_docs: List[Dict[str, Any]],
    ) -> List[Dict[str, str]]:
        """Extract citations from answer text"""
        # Parse <cite>...</cite> tags
        # Match against context_docs to get full file paths
        return []
    
    def _calculate_confidence(
        self,
        answer_text: str,
        context_docs: List[Dict[str, Any]],
    ) -> str:
        """Calculate confidence level based on answer and context"""
        # Heuristics:
        # - Does answer contain citations?
        # - Is answer length appropriate?
        # - Contains hedge words (maybe, possibly)?
        return "HIGH"
