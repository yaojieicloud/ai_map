# AiModelExceptionIsRetryable Property

| AiModelExceptionIsRetryable Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value indicating whether the error is transient and may succeed if retried.

            Examples of retryable errors include rate limiting (429) and server errors (5xx).Namespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool IsRetryable { get; }
```

##### Property Value
Type:Boolean
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[AiModelException Class](T_Spotfire_Dxp_Framework_Ai_AiModelException.md)[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)