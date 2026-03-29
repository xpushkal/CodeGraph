"""
Graph Service
Neo4j dependency graph operations
"""

from typing import List, Dict, Any
from neo4j import AsyncGraphDatabase

from codegraph.core.config import get_settings

settings = get_settings()


class GraphService:
    """Handles dependency graph operations"""
    
    def __init__(self):
        self.driver = AsyncGraphDatabase.driver(
            settings.NEO4J_URL,
            auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD),
        )
    
    async def find_dependents(
        self,
        node_id: str,
        max_depth: int = 2,
    ) -> List[Dict[str, Any]]:
        """
        Find all nodes that depend on the given node
        
        Args:
            node_id: Starting node ID (e.g., "file.py::ClassName")
            max_depth: Maximum traversal depth
        
        Returns:
            List of dependent nodes with metadata
        """
        async with self.driver.session() as session:
            result = await session.run(
                """
                MATCH path = (dependent)-[:CALLS|IMPORTS*1..""" + str(max_depth) + """]->(target)
                WHERE target.id = $node_id
                RETURN dependent, length(path) as depth
                ORDER BY depth ASC
                """,
                node_id=node_id,
            )
            
            dependents = []
            async for record in result:
                node = record["dependent"]
                dependents.append({
                    "id": node["id"],
                    "type": node["type"],
                    "name": node["name"],
                    "file": node["file"],
                    "depth": record["depth"],
                })
            
            return dependents
    
    async def find_call_path(
        self,
        start_node_id: str,
        end_node_id: str,
    ) -> List[List[str]]:
        """
        Find call paths between two nodes
        
        Returns:
            List of paths (each path is list of node IDs)
        """
        async with self.driver.session() as session:
            result = await session.run(
                """
                MATCH path = shortestPath(
                    (start {id: $start_id})-[:CALLS*]->(end {id: $end_id})
                )
                RETURN [node in nodes(path) | node.id] as path_nodes
                LIMIT 10
                """,
                start_id=start_node_id,
                end_id=end_node_id,
            )
            
            paths = []
            async for record in result:
                paths.append(record["path_nodes"])
            
            return paths
    
    async def close(self):
        """Close driver connection"""
        await self.driver.close()
