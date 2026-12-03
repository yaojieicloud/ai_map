# AiModelChatCompletionT Method (AiChatHistory)

| AiModelChatCompletionT Method (AiChatHistory) | Spotfire 15.1 API Reference |
| --- | --- |
Gets a chat completion with a structured response from the AI model based on the provided chat history.

            The AI model generates a JSON schema fromTand uses structured output

            to ensure the response conforms to the schema. The response is then deserialized intoT.Namespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract T ChatCompletion<T>( AiChatHistory history ) where T : class
```

##### Parameters
historyType:[Spotfire.Dxp.Framework.AiAiChatHistory](T_Spotfire_Dxp_Framework_Ai_AiChatHistory.md)The chat history.
##### Type Parameters
TThe return type. Should be a simple type with just get/set properties that easily maps to JSON.
##### Return Value
Type:TThe deserialized structured response.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [AiModelException](T_Spotfire_Dxp_Framework_Ai_AiModelException.md) | Thrown when the AI model provider returns an error. |
| ArgumentException | Thrown if deserialization fails. |

## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[AiModel Class](T_Spotfire_Dxp_Framework_Ai_AiModel.md)ChatCompletion Overload[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)