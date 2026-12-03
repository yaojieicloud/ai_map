# CustomWizardPromptControlPage Class

| CustomWizardPromptControlPage Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for implementing a page in a prompting wizard using a HTML Form.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Web.FormsCustomWizardPromptControlPageNamespace:[Spotfire.Dxp.Web.Forms](N_Spotfire_Dxp_Web_Forms.md)Assembly:Spotfire.Dxp.Web (in Spotfire.Dxp.Web.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnGetContentsCore(TextWriter)](M_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage_OnGetContentsCore.md) | Supply the HTML contents of the form using the specified writer. |
|   | [OnGetContentsCore(HtmlTextWriter)](M_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage_OnGetContentsCore_1.md) | Obsolete.Supply the HTML contents of the form using the specified writer. |
|   | [OnGetScriptsCore](M_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage_OnGetScriptsCore.md) | Supply any additional scripts using the string builder. |
|   | [OnLeavePageCore](M_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage_OnLeavePageCore.md) | Handle the result from the form. This method will be called when the prompt is confirmed or when going back and forth in a wizard. |
|   | [OnValidatePromptCore](M_Spotfire_Dxp_Web_Forms_CustomWizardPromptControlPage_OnValidatePromptCore.md) | Validate the current wizard step. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Web.Forms Namespace](N_Spotfire_Dxp_Web_Forms.md)