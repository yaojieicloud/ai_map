# CustomDataWriter Class

| CustomDataWriter Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for custom data writers. Extend this class to 

            implement a custom data writer.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ExportDataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md)Spotfire.Dxp.Application.ExtensionCustomDataWriterNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class CustomDataWriter : DataWriter
```

The CustomDataWriter type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomDataWriter](M_Spotfire_Dxp_Application_Extension_CustomDataWriter__ctor.md) | Initializes a new instance of the CustomDataWriter class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanWriteFromReader](P_Spotfire_Dxp_Data_Export_DataWriter_CanWriteFromReader.md) | Gets a value indicating whether this instance can write from reader.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanWriteFromReaderCore](M_Spotfire_Dxp_Data_Export_DataWriter_CanWriteFromReaderCore.md) | Gets a value indicating whether Write(Stream, DataRowReader, DataRowReaderColumnCollection) method has been overridden.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [Write(Stream, DataRowReader)](M_Spotfire_Dxp_Data_Export_DataWriter_Write.md) | Writes data from DataRowReader to the specified stream.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
|   | [Write(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_1.md) | Writes data from DataRowReader to the specified stream.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
|   | [Write(Stream, DataTable, IEnumerableInt32, IEnumerableString)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_2.md) | Writes data from a DataTable to the specified stream.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
|   | [WriteCore(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_WriteCore.md) | Writes data from DataRowReader to the specified stream. Note that the CanWriteFromReader method must be overridden as well to indicate for API users if the DataWriter has implemented this method.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
|   | [WriteCore(Stream, DataTable, IEnumerableInt32, IEnumerableString)](M_Spotfire_Dxp_Data_Export_DataWriter_WriteCore_1.md) | Writes data from a DataTable to the specified stream.(Inherited from[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)