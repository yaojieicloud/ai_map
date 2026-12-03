# PromptControlT Class

| PromptControlT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class implementation for the user interface of prompt used in the

            Web Player.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Web.FormsPromptControl](T_Spotfire_Dxp_Web_Forms_PromptControl.md)Spotfire.Dxp.Web.FormsPromptControlT[Spotfire.Dxp.Web.FormsCustomWizardPromptControl](T_Spotfire_Dxp_Web_Forms_CustomWizardPromptControl.md)Namespace:[Spotfire.Dxp.Web.Forms](N_Spotfire_Dxp_Web_Forms.md)Assembly:Spotfire.Dxp.Web (in Spotfire.Dxp.Web.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class PromptControl<T> : PromptControl
```

##### Type Parameters
TThe type of the prompt model, that is, the object that contains the state

            of the prompt. Note that if the state object on the client and the one

            stored on the server are to be different,Tis

            be the type of the client model.
The PromptControlT type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
An instance of this class is automatically created and returned to the

            Web Player clients when a document containing a prompt model associated

            with this type is opened.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Web.Forms Namespace](N_Spotfire_Dxp_Web_Forms.md)