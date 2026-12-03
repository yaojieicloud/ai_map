# AiToolT Constructor

| AiToolT Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[AiToolT](T_Spotfire_Dxp_Framework_Ai_AiTool_1.md)class.Namespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public AiTool( string name, string description, Func<T, Object> callback )
```

##### Parameters
nameType:SystemStringThe tool name.descriptionType:SystemStringA description of what the tool does, used by the model to decide when to call it.callbackType:SystemFunc[T](T_Spotfire_Dxp_Framework_Ai_AiTool_1.md),ObjectThe callback invoked with the deserialized arguments when the model calls this tool.
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[AiToolT Class](T_Spotfire_Dxp_Framework_Ai_AiTool_1.md)[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)