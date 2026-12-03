# CustomControlStateTNode Class

| CustomControlStateTNode Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Base class for implementing state for custom web controls.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExtensionCustomControlState](T_Spotfire_Dxp_Application_Extension_CustomControlState.md)Spotfire.Dxp.Application.ExtensionCustomControlStateTNode[Spotfire.Dxp.Application.ExtensionVisualControlStateTVisual, TValue](T_Spotfire_Dxp_Application_Extension_VisualControlState_2.md)Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Spotfire.Dxp.Application.Extension.CustomVisualView instead.")] public class CustomControlState<TNode> : CustomControlState, IDisposable where TNode : DocumentNode
```

##### Type Parameters
TNode
The CustomControlStateTNode type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomControlStateTNode](M_Spotfire_Dxp_Application_Extension_CustomControlState_1__ctor.md) | Constructor for CustomControlState. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [EventManager](P_Spotfire_Dxp_Application_Extension_CustomControlState_1_EventManager.md) | Gets an ExternalEventManager that can be used to subscribe to events from the document. |
|   | [Node](P_Spotfire_Dxp_Application_Extension_CustomControlState_1_Node.md) | Gets the DocumentNode. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Application_Extension_CustomControlState_1_Dispose.md) | Implements the IDisposable pattern. |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Application_Extension_CustomControlState_1_Dispose_1.md) | Implements the IDisposable pattern. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)