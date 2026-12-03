# PromptControl Class

| PromptControl Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class implementation for the user interface of prompt used in the

            Web Player.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Web.FormsPromptControl[Spotfire.Dxp.Web.FormsPromptControlT](T_Spotfire_Dxp_Web_Forms_PromptControl_1.md)Namespace:[Spotfire.Dxp.Web.Forms](N_Spotfire_Dxp_Web_Forms.md)Assembly:Spotfire.Dxp.Web (in Spotfire.Dxp.Web.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class PromptControl
```

The PromptControl type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
This is the base type that is used when registering a

            prompt user interface in the[ViewRegistry](T_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry.md).

            Implementations of this class will have to define methods that contain

            logic which will render the prompt in HTML and scripts necessary to

            obtain the desired user interaction with the prompt.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Web.Forms Namespace](N_Spotfire_Dxp_Web_Forms.md)[Spotfire.Dxp.Web.FormsPromptControlT](T_Spotfire_Dxp_Web_Forms_PromptControl_1.md)