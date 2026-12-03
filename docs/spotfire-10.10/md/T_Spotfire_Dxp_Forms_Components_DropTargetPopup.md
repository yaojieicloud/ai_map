# DropTargetPopup Class

| DropTargetPopup Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Component that displays a popup with drop targets. It is typically used to configure visualization properties via drag and drop.
## Inheritance Hierarchy

---
SystemObjectSystemMarshalByRefObjectSystem.ComponentModelComponentSpotfire.Dxp.Forms.ComponentsDropTargetPopupNamespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[DefaultEventAttribute("Popup")] public sealed class DropTargetPopup : Component
```

The DropTargetPopup type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DropTargetPopup](M_Spotfire_Dxp_Forms_Components_DropTargetPopup__ctor.md) | Initializes a new DropTargetPopup instance. |
|   | [DropTargetPopup(IContainer)](M_Spotfire_Dxp_Forms_Components_DropTargetPopup__ctor_1.md) | Initializes a new DropTargetPopup instance, and adds it to the specified IContainer. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddItem](M_Spotfire_Dxp_Forms_Components_DropTargetPopup_AddItem.md) | Adds a drop target to this popup. |
|   | [ClearItems](M_Spotfire_Dxp_Forms_Components_DropTargetPopup_ClearItems.md) | Removes all drop targets from this popup. |
|   | CreateObjRef | Creates an object that contains all the relevant information required to generate a proxy used to communicate with a remote object.(Inherited fromMarshalByRefObject.) |
|   | Dispose | Releases all resources used by the Component.(Inherited fromComponent.) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetLifetimeService | Retrieves the current lifetime service object that controls the lifetime policy for this instance.(Inherited fromMarshalByRefObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Hide](M_Spotfire_Dxp_Forms_Components_DropTargetPopup_Hide.md) | Hides the popup. |
|   | [Initialize](M_Spotfire_Dxp_Forms_Components_DropTargetPopup_Initialize.md) | Initalizes this component. |
|   | InitializeLifetimeService | Obtains a lifetime service object to control the lifetime policy for this instance.(Inherited fromMarshalByRefObject.) |
|   | [Show(DragEventArgs)](M_Spotfire_Dxp_Forms_Components_DropTargetPopup_Show.md) | Shows the drop target popup centered in its owning control. |
|   | [Show(DragEventArgs, Rectangle)](M_Spotfire_Dxp_Forms_Components_DropTargetPopup_Show_1.md) | Shows the drop target popup centered in a rectangle. |
|   | ToString | Returns a String containing the name of the Component, if any. This method should not be overridden.(Inherited fromComponent.) |
Top
## Events

---

|   | Name | Description |
| --- | --- | --- |
|   | [Popup](E_Spotfire_Dxp_Forms_Components_DropTargetPopup_Popup.md) | Occurs when the popup is initially shown. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)