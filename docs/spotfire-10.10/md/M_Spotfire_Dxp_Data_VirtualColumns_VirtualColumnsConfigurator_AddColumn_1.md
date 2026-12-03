# VirtualColumnsConfiguratorAddColumn Method (String, DataType, String, String, VirtualColumnInputIdentifier, DataColumnProperties)

| VirtualColumnsConfiguratorAddColumn Method (String, DataType, String, String, VirtualColumnInputIdentifier, DataColumnProperties) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds the column.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void AddColumn( string name, DataType dataType, string contentType, string externalId, VirtualColumnInputIdentifier inputIdentifier, DataColumnProperties properties )
```

##### Parameters
nameType:SystemStringThe name.dataTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The data type.contentTypeType:SystemStringThe content type.externalIdType:SystemStringAn identifier for the column. Unlikenamethis will 

            remain constant throughout the lifetime of column and used to uniquely identify it within the producer.inputIdentifierType:[Spotfire.Dxp.Data.VirtualColumnsVirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)The identifier for the collection of inputs for this column. This identifier

            is declared in the public new abstract class VirtualColumnInputIdentifiers that should be present in each

            VirtualColumnProducer. It is associated with an VirtualColumnInputCollection through usage of the methods

            CreateInputs, GetInputs and SetInputs on VirtualColumnProducer. The columns of the same producer can have

            the same or separate inputs and should then be given the corresponding identifiers here. Once a column is 

            associated with an input collection only values from those inputs will be present in the VirtualValueRequests 

            for values in that column.propertiesType:[Spotfire.Dxp.DataDataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md)A collection of any extra properties.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifname,dataType,externalId,inputIdentifierorpropertiesare null. |
| ArgumentException | IfnameorexternalIdare the empty string. |
| InvalidOperationException | If this method is not called from ConfigureColumnsCore or the external ids are not unique within the producer. |

## Remarks

---
The first four parameters takes precedence over any set in the properties collection.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VirtualColumnsConfigurator Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnsConfigurator.md)AddColumn Overload[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)