# SbdfMetadataCollection Class

| SbdfMetadataCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents metadata for a table or column in SBDF.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.SbdfSbdfMetadataCollection[Spotfire.Dxp.Data.Formats.SbdfSbdfColumnMetadata](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnMetadata.md)[Spotfire.Dxp.Data.Formats.SbdfSbdfTableMetadata](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableMetadata.md)[Spotfire.Dxp.Data.Formats.SbdfSbdfTableMetadataBuilder](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableMetadataBuilder.md)Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class SbdfMetadataCollection : IEnumerable<SbdfMetadataProperty>, IEnumerable
```

The SbdfMetadataCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_Count.md) | Gets the number of properties in the collection. |
|   | [IsImmutable](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_IsImmutable.md) | Gets a value indicating whether this instance is immutable or not. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddMetadataCollection](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddMetadataCollection.md) | Adds the contents of source to this instance. |
|   | [AddProperty(SbdfMetadataProperty)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddProperty.md) | Adds a new metadata property to the collection. |
|   | [AddProperty(String, Int32)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddProperty_1.md) | Adds a new metadata property to the collection. |
|   | [AddProperty(String, String)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddProperty_2.md) | Adds a new metadata property to the collection. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_GetEnumerator.md) | Gets an enumerator with all metadata properties in the collection. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetPropertyT](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_GetProperty__1.md) | Gets the value of a metadata property. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [RemoveProperty](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_RemoveProperty.md) | Removes the property with the specified name from the collection. |
|   | [SetImmutable](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_SetImmutable.md) | Sets this instance as read-only. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetProperty(String, SbdfMetadataProperty)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_TryGetProperty.md) | Looks up a metadata property by name. |
|   | [TryGetPropertyT(String, T)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_TryGetProperty__1.md) | Gets the value of a metadata property. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_System_Collections_IEnumerable_GetEnumerator.md) | Gets an enumerator with all metadata properties in the collection. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)