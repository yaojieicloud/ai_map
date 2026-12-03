# DatabaseDataSourceSettings Class

| DatabaseDataSourceSettings Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Settings for the[DatabaseDataSource](T_Spotfire_Dxp_Data_Import_DatabaseDataSource.md)class.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.ImportDatabaseDataSourceSettingsNamespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public class DatabaseDataSourceSettings : ISerializable
```

The DatabaseDataSourceSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DatabaseDataSourceSettings(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings__ctor.md) | Initializes a new instance of the DatabaseDataSourceSettings class. |
|   | [DatabaseDataSourceSettings(String, String, String)](M_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings__ctor_1.md) | Initializes a new instance of the DatabaseDataSourceSettings class. |
|   | [DatabaseDataSourceSettings(String, String, String, Boolean)](M_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings__ctor_2.md) | Initializes a new instance of the DatabaseDataSourceSettings class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AllowSavingCredentials](P_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings_AllowSavingCredentials.md) | Gets or sets weather credentials are allowed to be saved with the data source. |
|   | [ConnectionString](P_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings_ConnectionString.md) | Gets or sets the connection string. |
|   | [IntegratedSecurity](P_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings_IntegratedSecurity.md) | Gets or sets a value indicating whether integrated security is used. |
|   | [Password](P_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings_Password.md) | Gets or sets the password to use to connect to the data source. |
|   | [Provider](P_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings_Provider.md) | Gets or sets the provider. |
|   | [SqlStatement](P_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings_SqlStatement.md) | Gets or sets the SQL select query used to specify the data to retrieve. |
|   | [User](P_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings_User.md) | Gets or sets the user name to use to connect to the data source. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)