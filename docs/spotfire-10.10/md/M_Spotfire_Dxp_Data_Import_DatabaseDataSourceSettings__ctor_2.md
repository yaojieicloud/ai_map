# DatabaseDataSourceSettings Constructor (String, String, String, Boolean)

| DatabaseDataSourceSettings Constructor (String, String, String, Boolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[DatabaseDataSourceSettings](T_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings.md)class.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DatabaseDataSourceSettings( string provider, string connectionString, string sqlStatement, bool allowSavingCredentials )
```

##### Parameters
providerType:SystemStringThe invariant name of a .NET data source provider.connectionStringType:SystemStringThe connection string.sqlStatementType:SystemStringThe SQL statement.allowSavingCredentialsType:SystemBooleanIndicates if credentials in the connection string can saved
            in the serialized data.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DatabaseDataSourceSettings Class](T_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings.md)DatabaseDataSourceSettings Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)System.Data.CommonDbProviderFactories