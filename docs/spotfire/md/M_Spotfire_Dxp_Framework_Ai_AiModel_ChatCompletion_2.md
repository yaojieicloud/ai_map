# AiModelChatCompletion Method (AiChatHistory, IEnumerableAiTool, CompletionSettings)

| AiModelChatCompletion Method (AiChatHistory, IEnumerableAiTool, CompletionSettings) | Spotfire 15.1 API Reference |
| --- | --- |
Gets a chat completion from the AI model based on the provided chat history and tools.

            The model may invoke tools during the conversation and will return the final text response.Namespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract string ChatCompletion( AiChatHistory history, IEnumerable<AiTool> tools, CompletionSettings settings = null )
```

##### Parameters
historyType:[Spotfire.Dxp.Framework.AiAiChatHistory](T_Spotfire_Dxp_Framework_Ai_AiChatHistory.md)The chat history.toolsType:System.Collections.GenericIEnumerable[AiTool](T_Spotfire_Dxp_Framework_Ai_AiTool.md)The tools available for the model to call during completion.settings(Optional)Type:[Spotfire.Dxp.Framework.AiCompletionSettings](T_Spotfire_Dxp_Framework_Ai_CompletionSettings.md)The completion settings for the model.
##### Return Value
Type:StringThe final text response from the model.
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