# CustomVisualView Class

| CustomVisualView Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for the view of a[CustomVisual](T_Spotfire_Dxp_Application_Extension_CustomVisual.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionCustomVisualView[Spotfire.Dxp.Application.ExtensionCustomVisualViewT](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md)Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomVisualView : IDisposable
```

The CustomVisualView type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [IsEditing](P_Spotfire_Dxp_Application_Extension_CustomVisualView_IsEditing.md) | Gets a value indicating whether the current Spotfire UI is in editing mode. Controls used to enable authoring capabilities, such as axis selectors, should only be visible when the Spotfire UI is in editing mode. |
|   | [IsStatic](P_Spotfire_Dxp_Application_Extension_CustomVisualView_IsStatic.md) | Gets a value indicating whether this instance is a static view. A static view is used for printing, export and preview generation. Use this property to turn off animations and other features not desired in this case. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddEventHandler](M_Spotfire_Dxp_Application_Extension_CustomVisualView_AddEventHandler.md) | Adds an event handler which is called when any of the triggers fire. |
|   | [Dispose](M_Spotfire_Dxp_Application_Extension_CustomVisualView_Dispose.md) | Performs application-defined tasks associated with freeing, releasing, or resetting unmanaged resources. |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Application_Extension_CustomVisualView_Dispose_1.md) | Releases unmanaged and - optionally - managed resources. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Invalidate](M_Spotfire_Dxp_Application_Extension_CustomVisualView_Invalidate.md) | Invalidates the view which causes it to be redrawn. |
|   | [InvokeClientEventHandler](M_Spotfire_Dxp_Application_Extension_CustomVisualView_InvokeClientEventHandler.md) | Invokes the client event handler specified by name. A call to this method will result in a call to a function previously registered in the HTML/Javascript part of the UI with Spotfire.addEventHandler("myHandlerName", function); |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnUpdateRequiredCore](M_Spotfire_Dxp_Application_Extension_CustomVisualView_OnUpdateRequiredCore.md) | Override this method and call InvokeClientEventHandler() to make the HTML/Javascript part of the UI re-render itself. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)