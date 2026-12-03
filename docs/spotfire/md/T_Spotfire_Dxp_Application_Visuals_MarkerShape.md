# MarkerShape Class

| MarkerShape Class | Spotfire 15.1 API Reference |
| --- | --- |
Class for marker shapes.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsMarkerShapeNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(67, 0)] [ImmutableAttribute] public class MarkerShape : ISerializable
```

The MarkerShape type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [MarkerShape](M_Spotfire_Dxp_Application_Visuals_MarkerShape__ctor.md) | Initializes a new instance of the MarkerShape class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AnchorPointOverride](P_Spotfire_Dxp_Application_Visuals_MarkerShape_AnchorPointOverride.md) | Gets the anchor point override. Valid coordinates are in the range [-0.5, 0.5]. (-0.5, -0.5) is the top left corner of the image, and (0, 0) is at the center. By default, this property is null, which implies the anchor point is derived from the marker type. For the built-in markers, this is (0, 0). |
|   | [MarkerType](P_Spotfire_Dxp_Application_Visuals_MarkerShape_MarkerType.md) | Gets the type of the marker. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Clone](M_Spotfire_Dxp_Application_Visuals_MarkerShape_Clone.md) | Creates a copy of this marker shape. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WithAnchorPointOverride](M_Spotfire_Dxp_Application_Visuals_MarkerShape_WithAnchorPointOverride.md) | Creates a new MarkerShape instance with an updated value for the AnchorPointOverride property. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_MarkerShape_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Serialization. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)