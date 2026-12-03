# CustomPanelViewT Class

| CustomPanelViewT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents the view of a[CustomPanel](T_Spotfire_Dxp_Application_Extension_CustomPanel.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExtensionCustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md)Spotfire.Dxp.Application.ExtensionCustomPanelViewTNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddEventHandler](M_Spotfire_Dxp_Application_Extension_CustomPanelView_AddEventHandler.md) | Adds an event handler which is called when any of the triggers fire.(Inherited from[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md).) |
|   | [Dispose](M_Spotfire_Dxp_Application_Extension_CustomPanelView_Dispose.md) | Performs application-defined tasks associated with freeing, releasing, or resetting unmanaged resources.(Inherited from[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md).) |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Application_Extension_CustomPanelView_Dispose_1.md) | Releases unmanaged and - optionally - managed resources.(Inherited from[CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetEmbeddedResource](M_Spotfire_Dxp_Application_Extension_CustomPanelView_1_GetEmbeddedResource.md) | Gets the embedded resource specified by the name. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)