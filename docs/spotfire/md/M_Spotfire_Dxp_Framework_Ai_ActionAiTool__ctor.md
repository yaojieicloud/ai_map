# ActionAiTool Constructor

| ActionAiTool Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[ActionAiTool](T_Spotfire_Dxp_Framework_Ai_ActionAiTool.md)class.

            This overload accepts a dynamic callback object, which allows ClearScript to marshal

            a JavaScript function directly without requiring an explicit delegate conversion.Namespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ActionAiTool( string name, string description, string parametersJsonSchema, ActionAiToolToolCallback callback )
```

##### Parameters
nameType:SystemStringThe name of the tool. Must be a valid function name for the AI model.descriptionType:SystemStringA description of what the tool does, used by the model to decide when to call it.parametersJsonSchemaType:SystemStringA JSON Schema string describing the parameters the tool accepts.

            Example:{"properties": {"query": {"type": "string", "description": "The search query"}}, "required": ["query"]}callbackType:[Spotfire.Dxp.Framework.AiActionAiToolToolCallback](T_Spotfire_Dxp_Framework_Ai_ActionAiTool_ToolCallback.md)A callback object that is invoked when the model calls this tool.

            The argument is the JSON-serialized arguments from the model. The return value

            is serialized and sent back to the model as the tool result.

            This overload exists to support ClearScript interop where JavaScript functions

            cannot be automatically marshalled toFuncT, TResult.
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[ActionAiTool Class](T_Spotfire_Dxp_Framework_Ai_ActionAiTool.md)[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)