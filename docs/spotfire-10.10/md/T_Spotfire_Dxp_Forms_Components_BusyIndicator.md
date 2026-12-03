# BusyIndicator Class

| BusyIndicator Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Component that shows a busy indication in visualizations.
## Inheritance Hierarchy

---
SystemObjectSystemMarshalByRefObjectSystem.ComponentModelComponentSpotfire.Dxp.Forms.ComponentsBusyIndicatorNamespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[DefaultPropertyAttribute("DelayMilliseconds")] public sealed class BusyIndicator : Component
```

The BusyIndicator type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [BusyIndicator](M_Spotfire_Dxp_Forms_Components_BusyIndicator__ctor.md) | Initializes a new instance of the BusyIndicator class. |
|   | [BusyIndicator(IContainer)](M_Spotfire_Dxp_Forms_Components_BusyIndicator__ctor_1.md) | Initializes a new instance of the BusyIndicator class, and adds it to the specified IContainer. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DelayMilliseconds](P_Spotfire_Dxp_Forms_Components_BusyIndicator_DelayMilliseconds.md) | Gets or sets the time in milliseconds before this BusyIndicator should indicate busy state. Default is 2000 ms. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | CreateObjRef | Creates an object that contains all the relevant information required to generate a proxy used to communicate with a remote object.(Inherited fromMarshalByRefObject.) |
|   | Dispose | Releases all resources used by the Component.(Inherited fromComponent.) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetLifetimeService | Retrieves the current lifetime service object that controls the lifetime policy for this instance.(Inherited fromMarshalByRefObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Initialize](M_Spotfire_Dxp_Forms_Components_BusyIndicator_Initialize.md) | Initializes the component with an owner and a model. |
|   | InitializeLifetimeService | Obtains a lifetime service object to control the lifetime policy for this instance.(Inherited fromMarshalByRefObject.) |
|   | ToString | Returns a String containing the name of the Component, if any. This method should not be overridden.(Inherited fromComponent.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)