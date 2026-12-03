# VirtualColumnProducerGetThreadingModelCore Method

| VirtualColumnProducerGetThreadingModelCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to specify the worker

            threading model of the producer's virtual value worker.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)[Spotfire.Dxp.Framework.ThreadingThreadingModel](T_Spotfire_Dxp_Framework_Threading_ThreadingModel.md)[Spotfire.Dxp.Data.VirtualColumnsVirtualValueWorkerTModel](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueWorker_1.md)