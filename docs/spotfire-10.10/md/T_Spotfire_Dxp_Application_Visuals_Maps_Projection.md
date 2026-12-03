# Projection Class

| Projection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a projection.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.MapsProjectionNamespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ImmutableAttribute] [PersistenceVersionAttribute(44, 0)] public sealed class Projection : IEquatable<Projection>, ISerializable
```

The Projection type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [Projection(String)](M_Spotfire_Dxp_Application_Visuals_Maps_Projection__ctor.md) | Initializes a new instance of the Projection class. |
|   | [Projection(String, String, String)](M_Spotfire_Dxp_Application_Visuals_Maps_Projection__ctor_1.md) | Initializes a new instance of the Projection class as a custom defined projection. This type of projection can be generated from imported GeoTIFF image files or from imported Shape files or they can be added by users. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Identifier](P_Spotfire_Dxp_Application_Visuals_Maps_Projection_Identifier.md) | Gets the identifier for this projection, typically an EPSG code on the form "EPSG:1234". The empty string for None. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals(Object)](M_Spotfire_Dxp_Application_Visuals_Maps_Projection_Equals_1.md) | Determines whether the specified Object is equal to the current Object.(OverridesObjectEquals(Object).) |
|   | [Equals(Projection)](M_Spotfire_Dxp_Application_Visuals_Maps_Projection_Equals.md) | Indicates whether the current object is equal to another object of the same type. |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Visuals_Maps_Projection_GetHashCode.md) | Serves as a hash function for a particular type.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Operators

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equality](M_Spotfire_Dxp_Application_Visuals_Maps_Projection_op_Equality.md) | Equality operator. |
|   | [Inequality](M_Spotfire_Dxp_Application_Visuals_Maps_Projection_op_Inequality.md) | Inequality operator. |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [None](F_Spotfire_Dxp_Application_Visuals_Maps_Projection_None.md) | The non-geographic projection. Typically used for showing an arbitrary background image without geographic context. |
|   | [WebMercator](F_Spotfire_Dxp_Application_Visuals_Maps_Projection_WebMercator.md) | The "Web Mercator (auxiliary sphere)" coordinate reference system. See http://www.epsg-registry.org for reference. |
|   | [Wgs84](F_Spotfire_Dxp_Application_Visuals_Maps_Projection_Wgs84.md) | The "WGS 84" projection/coordinate reference system. See http://www.epsg-registry.org for reference. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_Maps_Projection_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)