# SbdfColumnMetadata Class

| SbdfColumnMetadata Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents column-level metadata in SBDF.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.Formats.SbdfSbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md)Spotfire.Dxp.Data.Formats.SbdfSbdfColumnMetadataNamespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class SbdfColumnMetadata : SbdfMetadataCollection
```

The SbdfColumnMetadata type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [SbdfColumnMetadata](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnMetadata__ctor.md) | Initializes a new instance of the SbdfColumnMetadata class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AssignedProperties](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnMetadata_AssignedProperties.md) | Gets an enumerable over all non-standard metadata properties of the column. |
|   | [Count](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_Count.md) | Gets the number of properties in the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [DataType](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnMetadata_DataType.md) | Gets the data type of the column. |
|   | [IsImmutable](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_IsImmutable.md) | Gets a value indicating whether this instance is immutable or not.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [Name](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnMetadata_Name.md) | Gets the name of the column. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddMetadataCollection](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddMetadataCollection.md) | Adds the contents of source to this instance.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [AddProperty(SbdfMetadataProperty)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddProperty.md) | Adds a new metadata property to the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [AddProperty(String, Int32)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddProperty_1.md) | Adds a new metadata property to the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [AddProperty(String, String)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddProperty_2.md) | Adds a new metadata property to the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_GetEnumerator.md) | Gets an enumerator with all metadata properties in the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetPropertyT](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_GetProperty__1.md) | Gets the value of a metadata property.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ImmutableCopy](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnMetadata_ImmutableCopy.md) | Returns an immutable copy of this instance. |
|   | [MutableCopy](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnMetadata_MutableCopy.md) | Returns a mutable copy of this instance. |
|   | [RemoveProperty](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_RemoveProperty.md) | Removes the property with the specified name from the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetProperty(String, SbdfMetadataProperty)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_TryGetProperty.md) | Looks up a metadata property by name.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [TryGetPropertyT(String, T)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_TryGetProperty__1.md) | Gets the value of a metadata property.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [ValidateComplete](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnMetadata_ValidateComplete.md) | Validates that the properties 'Name' and 'DateType' are correctly set. Throws an ArgumentException if they are not valid. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_System_Collections_IEnumerable_GetEnumerator.md) | Gets an enumerator with all metadata properties in the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)