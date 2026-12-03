# CustomPanelViewT Class

| CustomPanelViewT Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the view of a[CustomPanel](T_Spotfire_Dxp_Application_Extension_CustomPanel.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExtensionCustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md)Spotfire.Dxp.Application.ExtensionCustomPanelViewTNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomPanelView<T> : CustomPanelView where T : CustomPanel
```

##### Type Parameters
TThe type of the custom panel.
The CustomPanelViewT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomPanelViewT](M_Spotfire_Dxp_Application_Extension_CustomPanelView_1__ctor.md) | Initializes a new instance of the CustomPanelViewT class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [IsEditing](P_Spotfire_Dxp_Application_Extension_CustomPanelView_IsEditing.md) | Gets a value indicating whether the current Spotfire UI is in editing mode. Controls used to enable authoring capabilities, such as axis selectors, should only be visible when the Spotfire UI is in editing mode.(Inherited from[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddEventHandler](M_Spotfire_Dxp_Application_Extension_CustomPanelView_AddEventHandler.md) | Adds an event handler which is called when any of the triggers fire.(Inherited from[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md).) |
|   | [Dispose](M_Spotfire_Dxp_Application_Extension_CustomPanelView_Dispose.md) | Performs application-defined tasks associated with freeing, releasing, or resetting unmanaged resources.(Inherited from[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md).) |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Application_Extension_CustomPanelView_Dispose_1.md) | Releases unmanaged and - optionally - managed resources.(Inherited from[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetEmbeddedResource](M_Spotfire_Dxp_Application_Extension_CustomPanelView_1_GetEmbeddedResource.md) | Gets the embedded resource specified by the name. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetResourceCore](M_Spotfire_Dxp_Application_Extension_CustomPanelView_1_GetResourceCore.md) | Override this method to serve GET requests made by the client. This method is called with an empty path value when the UI is initialized. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Invalidate](M_Spotfire_Dxp_Application_Extension_CustomPanelView_Invalidate.md) | Invalidates the view which causes it to be redrawn.(Inherited from[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md).) |
|   | [InvokeClientEventHandler](M_Spotfire_Dxp_Application_Extension_CustomPanelView_InvokeClientEventHandler.md) | Invokes the client event handler specified by name. A call to this method will result in a call to a function previously registered in the HTML/Javascript part of the UI with Spotfire.addEventHandler("myHandlerName", function);(Inherited from[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md).) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [ModifyCore](M_Spotfire_Dxp_Application_Extension_CustomPanelView_1_ModifyCore.md) | Override this method to modify the live node using the specified arguments. |
|   | [OnUpdateRequiredCore](M_Spotfire_Dxp_Application_Extension_CustomPanelView_OnUpdateRequiredCore.md) | Override this method and call InvokeClientEventHandler() to make the HTML/Javascript part of the UI re-render itself.(Inherited from[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md).) |
|   | [ReadCore](M_Spotfire_Dxp_Application_Extension_CustomPanelView_1_ReadCore.md) | Override this method to read from the snapshot node using the specified arguments. |
|   | [ResolveContentType](M_Spotfire_Dxp_Application_Extension_CustomPanelView_1_ResolveContentType.md) | Tries to determine the content type of the file specified by path. |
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