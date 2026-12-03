# AiModelException Class

| AiModelException Class | Spotfire 15.1 API Reference |
| --- | --- |
Exception thrown when an AI model request fails. Wraps provider-specific HTTP errors
            with structured information about the failure, including the model name, HTTP status code,
            and any error detail extracted from the provider's response.
## Inheritance Hierarchy

---
SystemObjectSystemExceptionSpotfire.Dxp.Framework.AiAiModelExceptionNamespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class AiModelException : Exception
```

The AiModelException type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | Data | Gets a collection of key/value pairs that provide additional user-defined information about the exception.(Inherited fromException.) |
|   | HelpLink | Gets or sets a link to the help file associated with this exception.(Inherited fromException.) |
|   | HResult | Gets or sets HRESULT, a coded numerical value that is assigned to a specific exception.(Inherited fromException.) |
|   | [HttpStatusCode](P_Spotfire_Dxp_Framework_Ai_AiModelException_HttpStatusCode.md) | Gets the HTTP status code returned by the AI model provider, or null if no HTTP response was received. |
|   | InnerException | Gets the Exception instance that caused the current exception.(Inherited fromException.) |
|   | [IsRetryable](P_Spotfire_Dxp_Framework_Ai_AiModelException_IsRetryable.md) | Gets a value indicating whether the error is transient and may succeed if retried. Examples of retryable errors include rate limiting (429) and server errors (5xx). |
|   | Message | Gets a message that describes the current exception.(Inherited fromException.) |
|   | [ModelName](P_Spotfire_Dxp_Framework_Ai_AiModelException_ModelName.md) | Gets the name of the AI model that produced the error. |
|   | [ProviderErrorMessage](P_Spotfire_Dxp_Framework_Ai_AiModelException_ProviderErrorMessage.md) | Gets the error detail extracted from the provider's response body, or null if none was available. |
|   | Source | Gets or sets the name of the application or the object that causes the error.(Inherited fromException.) |
|   | StackTrace | Gets a string representation of the immediate frames on the call stack.(Inherited fromException.) |
|   | TargetSite | Gets the method that throws the current exception.(Inherited fromException.) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetBaseException | When overridden in a derived class, returns the Exception that is the root cause of one or more subsequent exceptions.(Inherited fromException.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetObjectData | When overridden in a derived class, sets the SerializationInfo with information about the exception.(Inherited fromException.) |
|   | GetType | Gets the runtime type of the current instance.(Inherited fromException.) |
|   | ToString | Creates and returns a string representation of the current exception.(Inherited fromException.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)