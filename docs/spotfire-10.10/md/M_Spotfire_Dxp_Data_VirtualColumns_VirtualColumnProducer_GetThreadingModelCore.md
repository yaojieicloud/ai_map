# VirtualColumnProducerGetThreadingModelCore Method

| VirtualColumnProducerGetThreadingModelCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to specify the worker

            threading model of the producer's virtual value worker.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual ThreadingModel GetThreadingModelCore()
```

##### Return Value
Type:[ThreadingModel](T_Spotfire_Dxp_Framework_Threading_ThreadingModel.md)
## Remarks

---
The default model has one dedicated thread.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)[Spotfire.Dxp.Framework.ThreadingThreadingModel](T_Spotfire_Dxp_Framework_Threading_ThreadingModel.md)[Spotfire.Dxp.Data.VirtualColumnsVirtualValueWorkerTModel](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueWorker_1.md)