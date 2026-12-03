# GeographicExtent Class

| GeographicExtent Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents an extent in a map chart. This extent is generally geographical, but can also represent

            a non-geographical extent in the case of Projection.None.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.MapsGeographicExtentNamespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ImmutableAttribute] [PersistenceVersionAttribute(14, 0)] public sealed class GeographicExtent : ISerializable
```

The GeographicExtent type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [East](P_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent_East.md) | Gets the east value of the extent. |
|   | [North](P_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent_North.md) | Gets the north value of the extent. |
|   | [Projection](P_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent_Projection.md) | Gets the Projection in which the extent limits are expressed. |
|   | [South](P_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent_South.md) | Gets the south value of the extent. |
|   | [West](P_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent_West.md) | Gets the west value of the extent. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Create(Projection, Range, Range)](M_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent_Create.md) | Creates an extent with the provided limiting ranges. |
|   | [Create(Projection, Double, Double, Double, Double)](M_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent_Create_1.md) | Creates an extent with the provided limiting points. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)