package it.bivio.client;

import it.bivio.BivioMod;
import it.bivio.SentinellaEntity;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.MobRenderer;
import net.minecraft.client.renderer.entity.state.LivingEntityRenderState;
import net.minecraft.resources.Identifier;

public class SentinellaRenderer extends MobRenderer<SentinellaEntity, LivingEntityRenderState, SentinellaModel> {
    public SentinellaRenderer(EntityRendererProvider.Context ctx) {
        super(ctx, new SentinellaModel(ctx.bakeLayer(SentinellaModel.LAYER)), 0.5f);
    }

    @Override
    public LivingEntityRenderState createRenderState() {
        return new LivingEntityRenderState();
    }

    @Override
    public Identifier getTextureLocation(LivingEntityRenderState state) {
        return BivioMod.id("textures/entity/sentinella.png");
    }
}
