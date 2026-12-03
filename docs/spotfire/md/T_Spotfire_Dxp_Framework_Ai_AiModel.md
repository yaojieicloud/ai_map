# AiModel Class

| AiModel Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides access to AI model chat completion capabilities.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.AiAiModelNamespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class AiModel
```

The AiModel type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [AiModel](M_Spotfire_Dxp_Framework_Ai_AiModel__ctor.md) |   |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ChatCompletion(AiChatHistory)](M_Spotfire_Dxp_Framework_Ai_AiModel_ChatCompletion.md) | Gets the chat completion from the AI model based on the provided chat history. |
|   | [ChatCompletion(AiChatHistory, CompletionSettings)](M_Spotfire_Dxp_Framework_Ai_AiModel_ChatCompletion_1.md) | Gets a chat completion from the AI model based on the provided chat history and settings. |
|   | [ChatCompletion(AiChatHistory, IEnumerableAiTool, CompletionSettings)](M_Spotfire_Dxp_Framework_Ai_AiModel_ChatCompletion_2.md) | Gets a chat completion from the AI model based on the provided chat history and tools. The model may invoke tools during the conversation and will return the final text response. |
|   | [ChatCompletionT(AiChatHistory)](M_Spotfire_Dxp_Framework_Ai_AiModel_ChatCompletion__1.md) | Gets a chat completion with a structured response from the AI model based on the provided chat history. The AI model generates a JSON schema from T and uses structured output to ensure the response conforms to the schema. The response is then deserialized into T. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)