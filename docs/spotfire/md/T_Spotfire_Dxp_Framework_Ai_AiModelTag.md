# AiModelTag Class

| AiModelTag Class | Spotfire 15.1 API Reference |
| --- | --- |
Well-known tags that an administrator can assign to an AI model. Pass them to[GetModel(String, String)](M_Spotfire_Dxp_Framework_Ai_AiService_GetModel.md)to pick a model by capability. Administrators

            may also assign arbitrary custom tags (for example a domain such as "oil and gas"); these constants

            only name the built-in ones. Tags are matched case-insensitively.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.AiAiModelTagNamespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static class AiModelTag
```

The AiModelTag type exposes the following members.

## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [Coding](F_Spotfire_Dxp_Framework_Ai_AiModelTag_Coding.md) | The model has strong code generation and editing capabilities. |
|   | [Fast](F_Spotfire_Dxp_Framework_Ai_AiModelTag_Fast.md) | The model is expected to give fast responses, suitable for interactive or hot-path use. |
|   | [LongContext](F_Spotfire_Dxp_Framework_Ai_AiModelTag_LongContext.md) | The model supports a large context window (128k tokens or more). |
|   | [Multilingual](F_Spotfire_Dxp_Framework_Ai_AiModelTag_Multilingual.md) | The model has strong non-English language support. |
|   | [Streaming](F_Spotfire_Dxp_Framework_Ai_AiModelTag_Streaming.md) | The model can stream responses; a requirement for driving chat. |
|   | [Thinking](F_Spotfire_Dxp_Framework_Ai_AiModelTag_Thinking.md) | The model is capable of extended reasoning, suitable for driving agentic flows. |
|   | [Vision](F_Spotfire_Dxp_Framework_Ai_AiModelTag_Vision.md) | The model can interpret images; a requirement for most agentic flows. |
Top
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)