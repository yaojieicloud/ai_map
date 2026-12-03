# CustomWizardPromptControlPage Class

| CustomWizardPromptControlPage Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for implementing a page in a prompting wizard using a HTML Form.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Web.FormsCustomWizardPromptControlPageNamespace:[Spotfire.Dxp.Web.Forms](N_Spotfire_Dxp_Web_Forms.md)Assembly:Spotfire.Dxp.Web (in Spotfire.Dxp.Web.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class CustomWizardPromptControlPage
```

The CustomWizardPromptControlPage type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomWizardPromptControlPage](M_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage__ctor.md) | Initializes a new page instance. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ErrorMessage](P_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage_ErrorMessage.md) | Gets or sets the error message displayed when the prompt is validated and found invalid. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnGetContentsCore](M_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage_OnGetContentsCore.md) | Supply the contents of the form using the writer. |
|   | [OnGetScriptsCore](M_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage_OnGetScriptsCore.md) | Supply any additional scripts using the string builder. |
|   | [OnLeavePageCore](M_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage_OnLeavePageCore.md) | Handle the result from the form. This method will be called when the prompt is confirmed or when going back and forth in a wizard. |
|   | [OnValidatePromptCore](M_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage_OnValidatePromptCore.md) | Validate the current wizard step. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Web.Forms Namespace](N_Spotfire_Dxp_Web_Forms.md)