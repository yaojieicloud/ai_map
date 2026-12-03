# ZoomLevelRange Class

| ZoomLevelRange Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a range of zoom levels.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.Visuals.MapsZoomLevelRangeNamespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | [Equals(Object)](M_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_Equals_1.md) | Determines whether the specified object is equal to the current object.(OverridesObjectEquals(Object).) |
|   | [Equals(ZoomLevelRange)](M_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_Equals.md) | Indicates whether the current object is equal to another object of the same type. |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Visuals_Maps_ZoomLevelRange_GetHashCode.md) | Serves as the default hash function.(OverridesObjectGetHashCode.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)