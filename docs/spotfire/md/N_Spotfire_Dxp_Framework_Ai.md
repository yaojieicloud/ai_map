# Spotfire.Dxp.Framework.Ai Namespace

| Spotfire.Dxp.Framework.Ai Namespace | Spotfire 15.1 API Reference |
| --- | --- |

## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [ActionAiTool](T_Spotfire_Dxp_Framework_Ai_ActionAiTool.md) | Represents an AI tool that can be passed to chat completion to allow the model to invoke callbacks with structured arguments. |
|   | [AiChatHistory](T_Spotfire_Dxp_Framework_Ai_AiChatHistory.md) | Represents the chat history for an AI conversation. |
|   | [AiModel](T_Spotfire_Dxp_Framework_Ai_AiModel.md) | Provides access to AI model chat completion capabilities. |
|   | [AiModelException](T_Spotfire_Dxp_Framework_Ai_AiModelException.md) | Exception thrown when an AI model request fails. Wraps provider-specific HTTP errors with structured information about the failure, including the model name, HTTP status code, and any error detail extracted from the provider's response. |
|   | [AiModelTag](T_Spotfire_Dxp_Framework_Ai_AiModelTag.md) | Well-known tags that an administrator can assign to an AI model. Pass them to GetModel(String, String) to pick a model by capability. Administrators may also assign arbitrary custom tags (for example a domain such as "oil and gas"); these constants only name the built-in ones. Tags are matched case-insensitively. |
|   | [AiService](T_Spotfire_Dxp_Framework_Ai_AiService.md) | Provides access to AI model services for chat completion. |
|   | [AiTool](T_Spotfire_Dxp_Framework_Ai_AiTool.md) | A tool which can be invoked by an LLM with structured input parameters. |
|   | [AiToolT](T_Spotfire_Dxp_Framework_Ai_AiTool_1.md) | A generic AI tool that automatically deserializes JSON arguments into a strongly-typed parameter object of type T before invoking the callback. The tool schema is auto-generated from the public properties of T. |
|   | [CompletionSettings](T_Spotfire_Dxp_Framework_Ai_CompletionSettings.md) | Settings for controlling AI model chat completion behavior, such as structured output format. |

## Delegates

---

|   | Delegate | Description |
| --- | --- | --- |
|   | [ActionAiToolToolCallback](T_Spotfire_Dxp_Framework_Ai_ActionAiTool_ToolCallback.md) | Tool callback to be invoked by the AI model. Receives a JSON string with the arguments specified by the tool's JSON schema. The returned string will be sent back to the model as the tool result. |
