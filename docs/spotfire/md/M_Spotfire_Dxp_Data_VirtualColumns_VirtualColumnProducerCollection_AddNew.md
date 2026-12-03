# VirtualColumnProducerCollectionAddNew Method

| VirtualColumnProducerCollectionAddNew Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new column producer.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public VirtualColumnProducer AddNew( TypeIdentifier typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type identifier of the producer to add.
##### Return Value
Type:[VirtualColumnProducer](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)The newly created column producer instance.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If there's no registered virtual column producer with the given id. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualColumnProducerCollection Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducerCollection.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)