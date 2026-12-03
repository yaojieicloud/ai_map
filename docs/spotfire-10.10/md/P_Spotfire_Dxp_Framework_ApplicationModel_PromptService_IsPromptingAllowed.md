# PromptServiceIsPromptingAllowed Property

| PromptServiceIsPromptingAllowed Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets whether or not prompting is allowed in the running application instance.

            If this method returns false, calls toPrompt(Object, Type)will 

            fail by throwing anInvalidOperationException.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool IsPromptingAllowed { get; }
```

##### Property Value
Type:Booleantrueif prompting is allowed;falseotherwise.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PromptService Class](T_Spotfire_Dxp_Framework_ApplicationModel_PromptService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)