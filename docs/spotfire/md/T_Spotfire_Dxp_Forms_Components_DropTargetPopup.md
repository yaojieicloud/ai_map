# DropTargetPopup Class

| DropTargetPopup Class | Spotfire 15.1 API Reference |
| --- | --- |
Component that displays a popup with drop targets. It is typically used to configure visualization properties via drag and drop.
## Inheritance Hierarchy

---
SystemObjectSystemMarshalByRefObjectSystem.ComponentModelComponentSpotfire.Dxp.Forms.ComponentsDropTargetPopupNamespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)