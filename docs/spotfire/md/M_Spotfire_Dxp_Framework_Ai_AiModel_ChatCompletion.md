# AiModelChatCompletion Method (AiChatHistory)

| AiModelChatCompletion Method (AiChatHistory) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the chat completion from the AI model based on the provided chat history.Namespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract string ChatCompletion( AiChatHistory history )
```

##### Parameters
historyType:[Spotfire.Dxp.Framework.AiAiChatHistory](T_Spotfire_Dxp_Framework_Ai_AiChatHistory.md)The chat history.
##### Return Value
Type:StringThe chat completion.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [AiModelException](T_Spotfire_Dxp_Framework_Ai_AiModelException.md) | Thrown when the AI model provider returns an error. |

## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[AiModel Class](T_Spotfire_Dxp_Framework_Ai_AiModel.md)ChatCompletion Overload[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)