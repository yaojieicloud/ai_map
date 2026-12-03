# VisualControlStateTVisual, TValue Class

| VisualControlStateTVisual, TValue Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Keeps the state and visual model for a custom visual web control.

            The state is used to preserve data related to layout and rendering of

            a web control, which is important for web controls since they are disposed 

            after they have been rendered. Typically, this can be used to implement

            more efficient tooltips.

            The state is cleared when the model must be re-rendered, 

            that is, when the TVisual's[GetRenderTrigger](M_Spotfire_Dxp_Application_Visuals_VisualContent_GetRenderTrigger.md)fires.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExtensionCustomControlState](T_Spotfire_Dxp_Application_Extension_CustomControlState.md)[Spotfire.Dxp.Application.ExtensionCustomControlState](T_Spotfire_Dxp_Application_Extension_CustomControlState_1.md)TVisualSpotfire.Dxp.Application.ExtensionVisualControlStateTVisual, TValueNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Spotfire.Dxp.Application.Extension.CustomVisualView instead.")] public sealed class VisualControlState<TVisual, TValue> : CustomControlState<TVisual> where TVisual : VisualContent where TValue : class
```

##### Type Parameters
TVisualTValue
The VisualControlStateTVisual, TValue type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [VisualControlStateTVisual, TValue](M_Spotfire_Dxp_Application_Extension_VisualControlState_2__ctor.md) | Constructor for class VisualControlStateTVisual, TValue. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [EventManager](P_Spotfire_Dxp_Application_Extension_CustomControlState_1_EventManager.md) | Gets an ExternalEventManager that can be used to subscribe to events from the document.(Inherited from[CustomControlStateTNode](T_Spotfire_Dxp_Application_Extension_CustomControlState_1.md).) |
|   | [Node](P_Spotfire_Dxp_Application_Extension_CustomControlState_1_Node.md) | Gets the DocumentNode.(Inherited from[CustomControlStateTNode](T_Spotfire_Dxp_Application_Extension_CustomControlState_1.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Application_Extension_CustomControlState_1_Dispose.md) | Implements the IDisposable pattern.(Inherited from[CustomControlStateTNode](T_Spotfire_Dxp_Application_Extension_CustomControlState_1.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [SetValue](M_Spotfire_Dxp_Application_Extension_VisualControlState_2_SetValue.md) | Sets the state value. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetValue](M_Spotfire_Dxp_Application_Extension_VisualControlState_2_TryGetValue.md) | Tries to get the state value. |
Top
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)