# CustomWizardPromptControlPageOnValidatePromptCore Method

| CustomWizardPromptControlPageOnValidatePromptCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Validate the current wizard step.Namespace:[Spotfire.Dxp.Web.Forms](N_Spotfire_Dxp_Web_Forms.md)Assembly:Spotfire.Dxp.Web (in Spotfire.Dxp.Web.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected abstract bool OnValidatePromptCore( FormData data )
```

##### Parameters
dataType:[Spotfire.Dxp.Web.FormsFormData](T_Spotfire_Dxp_Web_Forms_FormData.md)The data sent from the client.
##### Return Value
Type:BooleanTrueif successfully validated; otherwiseFalse.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomWizardPromptControlPage Class](T_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage.md)[Spotfire.Dxp.Web.Forms Namespace](N_Spotfire_Dxp_Web_Forms.md)