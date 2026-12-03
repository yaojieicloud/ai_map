# PromptControl Class

| PromptControl Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class implementation for the user interface of prompt used in the

            Web Player.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Web.FormsPromptControl[Spotfire.Dxp.Web.FormsPromptControlT](T_Spotfire_Dxp_Web_Forms_PromptControl_1.md)Namespace:[Spotfire.Dxp.Web.Forms](N_Spotfire_Dxp_Web_Forms.md)Assembly:Spotfire.Dxp.Web (in Spotfire.Dxp.Web.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Web.Forms Namespace](N_Spotfire_Dxp_Web_Forms.md)[Spotfire.Dxp.Web.FormsPromptControlT](T_Spotfire_Dxp_Web_Forms_PromptControl_1.md)