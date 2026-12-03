# GeographicExtent Class

| GeographicExtent Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents an extent in a map chart. This extent is generally geographical, but can also represent

            a non-geographical extent in the case of Projection.None.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.MapsGeographicExtentNamespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)