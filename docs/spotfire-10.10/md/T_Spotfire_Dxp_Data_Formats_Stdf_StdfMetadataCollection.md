# StdfMetadataCollection Class

| StdfMetadataCollection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents metadata for a table or column in STDF.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.StdfStdfMetadataCollection[Spotfire.Dxp.Data.Formats.StdfStdfColumnMetadata](T_Spotfire_Dxp_Data_Formats_Stdf_StdfColumnMetadata.md)[Spotfire.Dxp.Data.Formats.StdfStdfTableMetadata](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableMetadata.md)[Spotfire.Dxp.Data.Formats.StdfStdfTableMetadataBuilder](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableMetadataBuilder.md)Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class StdfMetadataCollection : IEnumerable<StdfMetadataProperty>, IEnumerable
```

The StdfMetadataCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_Count.md) | Gets the number of properties in the collection. |
|   | [IsImmutable](P_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_IsImmutable.md) | Gets a value indicating whether this instance is immutable or not. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddOrReplaceProperty](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_AddOrReplaceProperty.md) | Adds or replaces a metadata property to the collection. |
|   | [AddProperty(StdfMetadataProperty)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_AddProperty.md) | Adds a new metadata property to the collection. |
|   | [AddProperty(String, Int32)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_AddProperty_1.md) | Adds a new metadata property to the collection. |
|   | [AddProperty(String, String)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_AddProperty_2.md) | Adds a new metadata property to the collection. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_GetEnumerator.md) | Gets an enumerator with all metadata properties in the collection. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetPropertyT](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_GetProperty__1.md) | Gets the value of a metadata property. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [RemoveProperty](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_RemoveProperty.md) | Removes the property with the specified name from the collection. |
|   | [SetImmutable](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_SetImmutable.md) | Sets this instance as read-only. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetProperty(String, StdfMetadataProperty)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_TryGetProperty.md) | Looks up a metadata property by name. |
|   | [TryGetPropertyT(String, T)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_TryGetProperty__1.md) | Gets the value of a metadata property. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_System_Collections_IEnumerable_GetEnumerator.md) | Gets an enumerator with all metadata properties in the collection. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)