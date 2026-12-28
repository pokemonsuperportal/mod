package it.bivio.client;

import it.bivio.BivioMod;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.ModelLayerRegistry;

public class BivioClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        ModelLayerRegistry.registerModelLayer(SentinellaModel.LAYER, SentinellaModel::layer);
        EntityRendererRegistry.register(BivioMod.SENTINELLA, SentinellaRenderer::new);
    }
}
