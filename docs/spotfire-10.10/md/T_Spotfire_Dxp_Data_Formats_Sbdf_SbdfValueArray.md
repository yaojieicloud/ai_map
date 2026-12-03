# SbdfValueArray Class

| SbdfValueArray Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Defines a class for holding and persisting arrays of values.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.SbdfSbdfValueArrayNamespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class SbdfValueArray
```

The SbdfValueArray type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_Count.md) | Gets the count of the items in the array. |
|   | [EncodingId](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_EncodingId.md) | Gets the encoding type id of this array. |
|   | [ValueType](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_ValueType.md) | Gets the type of the values of the array. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateBoolArrayEncoding](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_CreateBoolArrayEncoding.md) | Creates a new SbdfValueArray holding a packed bit array. |
|   | [CreateDefaultArrayEncoding(IList)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_CreateDefaultArrayEncoding_1.md) | Creates a default array encoding from the given parameters. |
|   | [CreateDefaultArrayEncoding(SbdfValueType, IList)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_CreateDefaultArrayEncoding.md) | Creates a default array encoding from the given parameters. |
|   | [CreatePlainArrayEncoding](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_CreatePlainArrayEncoding.md) | Creates a new plain array encoded SbdfValueArray. |
|   | [CreateRunLengthArrayEncoding](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_CreateRunLengthArrayEncoding.md) | Creates a new SbdfValueArray holding a run-length encoded array. |
|   | [Deserialize](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_Deserialize.md) | Deserializes an instance of a SbdfValueArray. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Serialize](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_Serialize.md) | Serializes this instance. |
|   | [Skip](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_Skip.md) | Skips reading an array and advances to the next position in the binary reader. |
|   | [ToArray](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueArray_ToArray.md) | Converts the contents of this instance to a normal Array. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)