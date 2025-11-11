"""
Code a ray.remote that receives a string. it runs throuh 3 itrations of the
same llm with diferent prompt. The outout of each prmpt goes directly inside the nex iteration.
The final output the gets input to a loval method and print in the console.

Alert: the second iteration returns a struct list[dict] where eaqcbh dict hold a key "prompt". for each: call the third iteration and add to a
self.total_prompt:str.
"""
import json

from gem_core.gem import Gem

GEM = Gem()

def process_split_response(response_struct:str):
    """
    receive stringified response -> list[dict] -> loop -> extend each item
    """
    try:
        struct:list[dict] = json.loads(response_struct)
        for item in struct:
            response = GEM.ask(extend(item["prompt"]))
            item["prompt"] = response
        return struct
    except Exception as e:
        print("Err split", e)
    return "{}"

def split(text:str):
    return f"""
    **ROLE**: You are a non-negotiable JSON output engine. Your sole function is to process the input text and return a single, valid JSON array.
    
    **CRITICAL RULE 1 (Format)**: Your response MUST begin with the opening bracket `[` and MUST end with the closing bracket `]`.
    **CRITICAL RULE 2 (Content)**: DO NOT include any explanatory text, markdown formatting (e.g., ```json), headers, titles, introductions, conclusions, or blank lines.
    
    **TASK**: Decompose the **INPUT TEXT** into a logical, sequential series of atomic sub-tasks.
    
    **INPUT TEXT**: 
    "{text}"
    
    **REQUIRED OUTPUT STRUCTURE (as raw JSON string)**: 
    [
      {{"prompt": "Step 1: [Detailed atomic instruction]"}},
      {{"prompt": "Step 2: [Detailed atomic instruction]"}},
      // ... continue with all required steps ...
      {{"prompt": "Step N: [Final atomic instruction]"}}
    ]
    """

def split_cfg():
    return{
    "temperature": 0.0,
    "response_mime_type": "application/json", # <-- FORCE JSON OUTPUT
    "response_schema": {
        "type": "array",
        "items": {
            "type": "object",
            "properties": {"prompt": {"type": "string"}},
            "required": ["prompt"],
        }
    }
}

def extend(text:str):
    return f"""
        **TASK**: Extend the given text by detailing ALL required, sequential steps to fully complete the implied task.

        **CRITICAL FOCUS**: Concentrate solely on the **single components** and **specific actions** required to ensure system stability, modularity, and a functional workflow.
        SEPPARATE EACH ACTION BY three trailing slashes ("---")
        
        **OUTPUT**: Return ONLY the extended, detailed text. Do not include introductory text, headers, or any other formatting outside the necessary content.
        
        **CONCENTRATE ON**:
        1.  **Component Creation**: Define the specific artifact (e.g., Database Schema, API Endpoint, Frontend Component, Unit Test File) to be created.
        2.  **Workflow Steps**: Detail the actions required for stability (e.g., 'Implement input validation on all form fields', 'Define API contract for data consistency').

        **TEXT TO EXTEND**: 
        "{text}"
        """

def build_prompts(command:str):
    response = GEM.ask(extend(command))
    print("EXTEND RES:", response)

    response:list[str] = response.split("---") #GEM.ask(split(response), config=split_cfg())
    print("SPLIT RES:", response)

    s_res: dict = json.loads(process_split_response(response))
    print(s_res)



if __name__ == "__main__":
    print("hello world")
    build_prompts("""

    PROMPT:
     
    
    
    

    # EXTRAS:
    - use clear oneliner comments before each fuction/method call and at the start of each method to intepret
    - use creative prints with emojicons
    - include th entire setup to init and run ray 
    - include a r.txt (requiremens)
    - proviede working ready2use code
    - define the entire codebase inside a single file
    - each worker must be deployed from 
    - define a clear step by step workflow hat executes each possibel cli action wrapped isnide a testing def and if name amin call
    - include funcitnoality to load picked datatypes(fucntions & classes) for all defined workflows inisde a ray.remote
    - use pyvis for rendering the generated graph file -> save the generated html file in content root
    - define each defined workflow inside a ray.remote
    - anaylze all included files for the exact code schema -> adapt your code 


    """)

