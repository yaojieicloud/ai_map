# ZoomLevelRange Class

| ZoomLevelRange Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a range of zoom levels.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.MapsZoomLevelRangeNamespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ImmutableAttribute] [PersistenceVersionAttribute(14, 0)] public sealed class ZoomLevelRange : ISerializable, IEquatable<ZoomLevelRange>
```

The ZoomLevelRange type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ZoomLevelRange](M_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange__ctor.md) | Initializes a new instance of the ZoomLevelRange class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [End](P_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_End.md) | Gets the ending (nearest) zoom level, or null if not limited to an ending zoom level. |
|   | [Start](P_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_Start.md) | Gets the starting (farthest) zoom level, or null if not limited to a starting zoom level. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals(Object)](M_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_Equals_1.md) | Determines whether the specified Object is equal to the current Object.(OverridesObjectEquals(Object).) |
|   | [Equals(ZoomLevelRange)](M_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_Equals.md) | Indicates whether the current object is equal to another object of the same type. |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_GetHashCode.md) | Serves as a hash function for a particular type.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Operators

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equality](M_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_op_Equality.md) | Equality operator. |
|   | [Inequality](M_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_op_Inequality.md) | Inequality operator. |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [Unlimited](F_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_Unlimited.md) | The unlimited zoom level range. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)