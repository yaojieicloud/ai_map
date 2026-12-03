# ActionAiToolToolCallback Delegate

| ActionAiToolToolCallback Delegate | Spotfire 15.1 API Reference |
| --- | --- |
Tool callback to be invoked by the AI model. Receives a JSON string with the arguments specified by the tool's JSON schema.

            The returned string will be sent back to the model as the tool result.Namespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public delegate string ToolCallback( string serializedArgs )
```

##### Parameters
serializedArgsType:SystemStringThe serialized arguments from the model.
##### Return Value
Type:StringThe serialized result to be sent back to the model.
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)