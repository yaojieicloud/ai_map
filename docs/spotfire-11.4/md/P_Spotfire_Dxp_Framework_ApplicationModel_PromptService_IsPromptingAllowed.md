# PromptServiceIsPromptingAllowed Property

| PromptServiceIsPromptingAllowed Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets whether or not prompting is allowed in the running application instance.

            If this method returns false, calls toPrompt(Object, Type)will 

            fail by throwing anInvalidOperationException.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PromptService Class](T_Spotfire_Dxp_Framework_ApplicationModel_PromptService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)