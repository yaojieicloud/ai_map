# DataFlow Class

| DataFlow Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a flow of data from the[DataSource](P_Spotfire_Dxp_Data_DataFlow_DataSource.md)through

            an ordered set of[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)'s.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)Spotfire.Dxp.DataDataFlowNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(29, 0)] public sealed class DataFlow : DataSource, IEquatable<DataFlow>
```

The DataFlow type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataSource](P_Spotfire_Dxp_Data_DataFlow_DataSource.md) | Gets a copy of the DataSource that this flow is based on. |
|   | [IsPromptingAllowed](P_Spotfire_Dxp_Data_DataSource_IsPromptingAllowed.md) | Gets or sets a value indicating whether prompting is allowed is allowed for this data source instance.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataSource_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataSource_Name.md) | Gets the display name of the data source. Same as the document title by default.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [ReuseSettingsWithoutPrompting](P_Spotfire_Dxp_Data_DataSource_ReuseSettingsWithoutPrompting.md) | Gets or sets a value indicating whether settings should be reused without prompting or not. Determines if the data source should be opened in silent mode, prompting the user only when necessary, or if the user should get a chance to modify the settings even if they are valid.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [Transformations](P_Spotfire_Dxp_Data_DataFlow_Transformations.md) | Get a read-only copy of the list of DataTransformation's. |
|   | [TypeId](P_Spotfire_Dxp_Data_DataSource_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Connect](M_Spotfire_Dxp_Data_DataSource_Connect.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [ConnectWithDelayedPrompting](M_Spotfire_Dxp_Data_DataSource_ConnectWithDelayedPrompting.md) | Creates a DataSourceConnection, using the specified serviceProvider and the settings in this data source instance. If needed, and allowed by the current prompt mode, the user may be prompted for additional settings.(Inherited from[DataSource](T_Spotfire_Dxp_Data_DataSource.md).) |
|   | [Equals(Object)](M_Spotfire_Dxp_Data_DataFlow_Equals_1.md) | Determines whether the specified Object is equal to the current Object.(OverridesObjectEquals(Object).) |
|   | [Equals(DataFlow)](M_Spotfire_Dxp_Data_DataFlow_Equals.md) | Indicates whether the current object is equal to another object of the same type. |
|   | [GetHashCode](M_Spotfire_Dxp_Data_DataFlow_GetHashCode.md) | Serves as a hash function for a particular type.(OverridesObjectGetHashCode.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataFlow_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object.(Overrides[DataSourceGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_DataSource_GetObjectData.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
This class is immutable with no public constructor; use a[DataFlowBuilder](T_Spotfire_Dxp_Data_DataFlowBuilder.md)to create an instance of this class.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)