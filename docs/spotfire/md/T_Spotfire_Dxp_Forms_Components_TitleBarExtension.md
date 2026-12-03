# TitleBarExtension Class

| TitleBarExtension Class | Spotfire 15.1 API Reference |
| --- | --- |
Component that enables extending the title bar of custom visuals and visualizations.
## Inheritance Hierarchy

---
SystemObjectSystemMarshalByRefObjectSystem.ComponentModelComponentSpotfire.Dxp.Forms.ComponentsTitleBarExtensionNamespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[DefaultEventAttribute("PopulateFeaturesMenu")] public sealed class TitleBarExtension : Component
```

The TitleBarExtension type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [TitleBarExtension](M_Spotfire_Dxp_Forms_Components_TitleBarExtension__ctor.md) | Initializes a new TitleBarExtension instance. |
|   | [TitleBarExtension(IContainer)](M_Spotfire_Dxp_Forms_Components_TitleBarExtension__ctor_1.md) | Initializes a new TitleBarExtension instance, and adds it to the specified IContainer. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | CreateObjRef | Creates an object that contains all the relevant information required to generate a proxy used to communicate with a remote object.(Inherited fromMarshalByRefObject.) |
|   | Dispose | Releases all resources used by the Component.(Inherited fromComponent.) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetLifetimeService | Retrieves the current lifetime service object that controls the lifetime policy for this instance.(Inherited fromMarshalByRefObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Initialize](M_Spotfire_Dxp_Forms_Components_TitleBarExtension_Initialize.md) | Initalizes this component. |
|   | InitializeLifetimeService | Obtains a lifetime service object to control the lifetime policy for this instance.(Inherited fromMarshalByRefObject.) |
|   | [PerformPopulateTitleBar](M_Spotfire_Dxp_Forms_Components_TitleBarExtension_PerformPopulateTitleBar.md) | Raises the PopulateTitleBar event. Used for explicitly re-populating the title bar. |
|   | ToString | Returns a String containing the name of the Component, if any. This method should not be overridden.(Inherited fromComponent.) |
Top
## Events

---

|   | Name | Description |
| --- | --- | --- |
|   | [EditProperties](E_Spotfire_Dxp_Forms_Components_TitleBarExtension_EditProperties.md) | Occurs when Properties is requested for the hosting CustomVisual. |
|   | [HelpRequested](E_Spotfire_Dxp_Forms_Components_TitleBarExtension_HelpRequested.md) | Occurs when Help is requested for the hosting CustomVisual. |
|   | [PopulateFeaturesMenu](E_Spotfire_Dxp_Forms_Components_TitleBarExtension_PopulateFeaturesMenu.md) | Occurs when the visualization features menu is requested for the hosting CustomVisual. |
|   | [PopulateTitleBar](E_Spotfire_Dxp_Forms_Components_TitleBarExtension_PopulateTitleBar.md) | Occurs when the visualization title bar is updated. Note: This may happen at any time; always use the current state of the hosting CustomVisual. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)